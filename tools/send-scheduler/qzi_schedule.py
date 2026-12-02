#!/usr/bin/env python3
"""QZI Labs send scheduler.

Works out WHEN to send each cold email, in the recipient's local time and in
Pakistan time (PKT), with daylight saving, local weekends, public holidays,
blackout periods, a daily cap and natural gaps between sends.

It never sends email. It only prints or writes a plan.

Commands
  windows  [--date YYYY-MM-DD]            send windows for every country, local and PKT
  now                                     which countries are in a window right now (PKT clock)
  plan     --in leads.csv [--start DATE]  assign a send slot to every lead, plus follow-ups
           [--out plan.csv] [--cap 30] [--seed 7]

Lead CSV columns (any order, extra columns ignored):
  country (code or name, required), region or state or city (optional),
  role or contact_role (optional), tier (A/B, optional), email, brand
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

try:  # public holidays; optional
    import holidays as _holidays
except ImportError:  # pragma: no cover
    _holidays = None

HERE = Path(__file__).resolve().parent
CONFIG_PATH = HERE / "send_windows.json"
DAY = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load_config(path: Path = CONFIG_PATH) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _t(s: str) -> time:
    h, m = s.split(":")
    return time(int(h), int(m))


class Scheduler:
    def __init__(self, cfg: dict | None = None):
        self.cfg = cfg or load_config()
        self.pkt = ZoneInfo(self.cfg["sender_tz"])
        self._hol_cache: dict = {}
        self.region_tz = {}
        for key in ("us_states", "ca_provinces", "au_states"):
            for tzname, codes in self.cfg.get(key, {}).items():
                for c in codes:
                    self.region_tz[(key, c.upper())] = tzname

    # ---------- lookups ----------
    def country_code(self, raw: str) -> str | None:
        s = (raw or "").strip()
        if not s:
            return None
        low = s.lower()
        alias = self.cfg["country_aliases"].get(low)
        if alias:
            return alias
        up = s.upper()
        if up in self.cfg["countries"] or up in self.cfg["do_not_cold_email"]:
            return up
        return None

    def tz_for(self, cc: str, region: str = "") -> tuple[ZoneInfo, str]:
        """Return (zone, how it was chosen)."""
        c = self.cfg["countries"][cc]
        reg = (region or "").strip()
        if reg:
            city = self.cfg["cities"].get(reg.lower())
            if city:
                return ZoneInfo(city), "city"
            key = {"US": "us_states", "CA": "ca_provinces", "AU": "au_states"}.get(cc)
            if key and (key, reg.upper()) in self.region_tz:
                return ZoneInfo(self.region_tz[(key, reg.upper())]), "state"
        if c.get("unknown_region_tz") and not reg:
            return ZoneInfo(c["unknown_region_tz"]), "unknown region: middle time zone"
        return ZoneInfo(c["tz"]), "country default"

    def role_for(self, raw: str) -> str:
        low = (raw or "").lower()
        for role in ("agency", "manager", "founder"):
            if any(k in low for k in self.cfg["role_keywords"][role]):
                return role
        return "founder"

    def holidays_for(self, cc: str, year: int) -> dict:
        key = (cc, year)
        if key in self._hol_cache:
            return self._hol_cache[key]
        out = {}
        if _holidays is not None:
            for spec in self.cfg["countries"][cc].get("holidays", []):
                country, _, subdiv = spec.partition(":")
                try:
                    h = _holidays.country_holidays(country, subdiv=subdiv or None, years=[year])
                    out.update(h)
                except Exception:  # unknown country in the library
                    pass
        self._hol_cache[key] = out
        return out

    def blackout_reason(self, cc: str, d: date) -> str | None:
        for set_name in self.cfg["countries"][cc].get("blackouts", []):
            for b in self.cfg["blackout_sets"].get(set_name, []):
                if date.fromisoformat(b["from"]) <= d <= date.fromisoformat(b["to"]):
                    return b["why"]
        return None

    def day_status(self, cc: str, d: date) -> str | None:
        """None if d is a usable local business day, else the reason it is not."""
        c = self.cfg["countries"][cc]
        if d.weekday() not in c["workdays"]:
            return "local weekend"
        hol = self.holidays_for(cc, d.year).get(d)
        if hol:
            return "public holiday: " + str(hol)
        return self.blackout_reason(cc, d)

    def in_ramadan(self, cc: str, d: date) -> bool:
        r = self.cfg.get("gulf_ramadan")
        return bool(r and self.cfg["countries"][cc].get("gulf")
                    and date.fromisoformat(r["from"]) <= d <= date.fromisoformat(r["to"]))

    def window(self, cc: str, role: str, which: str, d: date) -> tuple[time, time]:
        c = self.cfg["countries"][cc]
        if self.in_ramadan(cc, d):
            w = self.cfg["gulf_ramadan"]["role_windows"][role][which]
        else:
            w = c.get("role_windows", self.cfg["role_windows"])[role][which]
        start, end = _t(w[0]), _t(w[1])
        cutoff = c.get("friday_cutoff")
        if cutoff and d.weekday() == 4 and end > _t(cutoff):
            end = _t(cutoff)
            if start >= end:  # whole window falls after the cutoff
                return None, None
        return start, end

    def add_business_days(self, cc: str, d: date, n: int) -> date:
        while n > 0:
            d += timedelta(days=1)
            if self.day_status(cc, d) is None:
                n -= 1
        return d

    def next_business_day(self, cc: str, d: date) -> date:
        for _ in range(60):
            if self.day_status(cc, d) is None:
                return d
            d += timedelta(days=1)
        raise RuntimeError(f"no business day found for {cc} after {d}")

    def to_pkt(self, local_dt: datetime) -> datetime:
        return local_dt.astimezone(self.pkt)


# ---------- planning ----------
@dataclass
class Slot:
    lead: dict
    step: str
    cc: str
    tz: ZoneInfo
    tz_note: str
    role: str
    when: datetime  # aware, recipient local
    window: str
    note: str = ""


class Planner:
    def __init__(self, sched: Scheduler, cap: int | None = None, seed: int = 7):
        self.s = sched
        self.cap = cap or sched.cfg["daily_cap_per_inbox"]
        self.rng = random.Random(seed)
        self.taken: list[datetime] = []  # UTC instants already used
        self.per_pkt_day: dict[date, int] = {}
        g = sched.cfg["gap_minutes"]
        self.gap_min, self.gap_max = g[0], g[1]

    def _free(self, utc: datetime) -> bool:
        return all(abs((utc - t).total_seconds()) >= self.gap_min * 60 for t in self.taken)

    def place(self, cc: str, tz: ZoneInfo, role: str, which: str, day: date, max_days: int = 40):
        """Earliest free slot on or after `day` (local) inside the window. Returns aware local datetime."""
        d = day
        for _ in range(max_days):
            d = self.s.next_business_day(cc, d)
            start, end = self.s.window(cc, role, which, d)
            if start is not None:
                t = datetime.combine(d, start, tz) + timedelta(minutes=self.rng.randint(0, self.gap_max))
                limit = datetime.combine(d, end, tz)
                while t < limit:
                    utc = t.astimezone(timezone.utc)
                    pday = t.astimezone(self.s.pkt).date()
                    if self.per_pkt_day.get(pday, 0) < self.cap and self._free(utc):
                        self.taken.append(utc)
                        self.per_pkt_day[pday] = self.per_pkt_day.get(pday, 0) + 1
                        return t
                    t += timedelta(minutes=self.rng.randint(self.gap_min, self.gap_max))
            d += timedelta(days=1)
        return None

    def plan(self, leads: list[dict], start: date) -> tuple[list[Slot], list[tuple[dict, str]]]:
        cfg = self.s.cfg
        slots: list[Slot] = []
        skipped: list[tuple[dict, str]] = []
        prepared = []
        for lead in leads:
            raw = lead.get("country", "")
            cc = self.s.country_code(raw)
            if cc is None:
                skipped.append((lead, f"unknown country '{raw}'"))
                continue
            if cc in cfg["do_not_cold_email"]:
                skipped.append((lead, cfg["do_not_cold_email"][cc]))
                continue
            region = lead.get("region") or lead.get("state") or lead.get("city") or ""
            tz, how = self.s.tz_for(cc, region)
            role = self.s.role_for(lead.get("role") or lead.get("contact_role") or "")
            tier = (lead.get("tier") or "B").strip().upper()[:1] or "B"
            prepared.append((cfg["countries"][cc]["tier"], tier, lead, cc, tz, how, role))
        prepared.sort(key=lambda x: (x[1] != "A", x[0]))

        firsts = []
        for _, tier, lead, cc, tz, how, role in prepared:
            local_start = datetime.now(tz).date() if start is None else start
            when = self.place(cc, tz, role, cfg["step_window"]["E1"], local_start)
            if when is None:
                skipped.append((lead, "no free slot in the next 40 days"))
                continue
            note = "Ramadan hours" if self.s.in_ramadan(cc, when.date()) else ""
            slots.append(Slot(lead, "E1", cc, tz, how, role, when, cfg["step_window"]["E1"], note))
            firsts.append((tier, lead, cc, tz, how, role, when))

        for tier, lead, cc, tz, how, role, first in firsts:
            for step in cfg["followup_steps_by_tier"].get(tier, []):
                target = self.s.add_business_days(cc, first.date(), cfg["followup_business_days"][step])
                which = cfg["step_window"][step]
                when = self.place(cc, tz, role, which, target)
                if when is not None:
                    slots.append(Slot(lead, step, cc, tz, how, role, when, which))
        slots.sort(key=lambda s: s.when.astimezone(timezone.utc))
        return slots, skipped


# ---------- formatting ----------
def fmt_local(dt: datetime) -> str:
    return f"{DAY[dt.weekday()]} {dt:%d %b %Y %H:%M} {dt.tzname()}"


def fmt_pkt(dt: datetime) -> str:
    return f"{DAY[dt.weekday()]} {dt:%d %b %Y %H:%M} PKT"


def windows_table(s: Scheduler, d: date) -> list[dict]:
    rows = []
    for cc, c in s.cfg["countries"].items():
        tz = ZoneInfo(c["tz"])
        status = s.day_status(cc, d)
        for role in ("founder", "manager"):
            row = {"country": cc, "name": c["name"], "role": role, "date": d.isoformat(),
                   "local_tz": f"{c['tz']} ({datetime.combine(d, time(12), tz).tzname()})",
                   "status": status or "business day"}
            for which in ("primary", "secondary"):
                a, b = s.window(cc, role, which, d)
                if a is None:
                    row[which] = "none (Friday cutoff)"
                    row[which + "_pkt"] = ""
                    continue
                la, lb = datetime.combine(d, a, tz), datetime.combine(d, b, tz)
                pa, pb = s.to_pkt(la), s.to_pkt(lb)
                shift = "" if pa.date() == d else f" ({DAY[pa.weekday()]})"
                row[which] = f"{a:%H:%M}-{b:%H:%M}"
                row[which + "_pkt"] = f"{pa:%H:%M}-{pb:%H:%M}{shift}"
            rows.append(row)
    return rows


def now_status(s: Scheduler, now_utc: datetime | None = None) -> list[str]:
    now_utc = now_utc or datetime.now(timezone.utc)
    lines = [f"Now: {fmt_pkt(now_utc.astimezone(s.pkt))}"]
    for cc, c in s.cfg["countries"].items():
        tz = ZoneInfo(c["tz"])
        local = now_utc.astimezone(tz)
        for role in ("founder", "manager"):
            state = None
            d = local.date()
            for _ in range(14):
                if s.day_status(cc, d) is None:
                    for which in ("primary", "secondary"):
                        a, b = s.window(cc, role, which, d)
                        if a is None:
                            continue
                        la, lb = datetime.combine(d, a, tz), datetime.combine(d, b, tz)
                        if la <= local < lb:
                            state = f"IN WINDOW ({which}) until {s.to_pkt(lb):%H:%M} PKT"
                        elif local < la and state is None:
                            state = f"next {which} window {fmt_pkt(s.to_pkt(la))}"
                        if state:
                            break
                if state:
                    break
                d += timedelta(days=1)
            lines.append(f"  {cc} {role:8} local {local:%a %H:%M}: {state}")
    return lines


def read_leads(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig", errors="ignore") as f:
        return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("windows")
    w.add_argument("--date", default=None)
    sub.add_parser("now")
    p = sub.add_parser("plan")
    p.add_argument("--in", dest="inp", required=True)
    p.add_argument("--start", default=None)
    p.add_argument("--out", default=None)
    p.add_argument("--cap", type=int, default=None)
    p.add_argument("--seed", type=int, default=7)
    a = ap.parse_args(argv)
    s = Scheduler()

    if a.cmd == "windows":
        d = date.fromisoformat(a.date) if a.date else datetime.now(s.pkt).date()
        out = csv.DictWriter(sys.stdout, fieldnames=["country", "name", "role", "date", "local_tz", "status",
                                                     "primary", "primary_pkt", "secondary", "secondary_pkt"])
        out.writeheader()
        out.writerows(windows_table(s, d))
        return 0
    if a.cmd == "now":
        print("\n".join(now_status(s)))
        return 0

    leads = read_leads(a.inp)
    start = date.fromisoformat(a.start) if a.start else datetime.now(s.pkt).date()
    slots, skipped = Planner(s, cap=a.cap, seed=a.seed).plan(leads, start)
    fields = ["step", "email", "brand", "country", "role", "time_zone", "tz_from", "window",
              "local_send", "pkt_send", "utc_send", "note"]
    sink = open(a.out, "w", newline="", encoding="utf-8") if a.out else sys.stdout
    wr = csv.DictWriter(sink, fieldnames=fields)
    wr.writeheader()
    for sl in slots:
        wr.writerow({"step": sl.step, "email": sl.lead.get("email", ""), "brand": sl.lead.get("brand", ""),
                     "country": sl.cc, "role": sl.role, "time_zone": str(sl.tz), "tz_from": sl.tz_note,
                     "window": sl.window, "local_send": fmt_local(sl.when), "pkt_send": fmt_pkt(s.to_pkt(sl.when)),
                     "utc_send": sl.when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "note": sl.note})
    if a.out:
        sink.close()
    print(f"planned {len(slots)} sends; skipped {len(skipped)} leads", file=sys.stderr)
    for lead, why in skipped[:50]:
        print(f"  skipped {lead.get('brand') or lead.get('email') or '?'}: {why}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
