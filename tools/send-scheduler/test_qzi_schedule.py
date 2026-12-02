"""Tests for qzi_schedule.py. Run: python3 -m unittest test_qzi_schedule.py"""
import unittest
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo

from qzi_schedule import Planner, Scheduler, windows_table

S = Scheduler()
PKT = ZoneInfo("Asia/Karachi")


def pkt(local_str, tzname):
    return datetime.fromisoformat(local_str).replace(tzinfo=ZoneInfo(tzname)).astimezone(PKT).strftime("%a %H:%M")


class TimeZoneConversion(unittest.TestCase):
    def test_us_east_dst_switch_14_march_2027(self):
        self.assertEqual(pkt("2027-03-11T07:30", "America/New_York"), "Thu 17:30")  # EST, UTC-5
        self.assertEqual(pkt("2027-03-16T07:30", "America/New_York"), "Tue 16:30")  # EDT, UTC-4

    def test_uk_dst_switch_28_march_2027(self):
        self.assertEqual(pkt("2027-03-25T07:30", "Europe/London"), "Thu 12:30")  # GMT
        self.assertEqual(pkt("2027-03-30T07:30", "Europe/London"), "Tue 11:30")  # BST

    def test_sydney_dst_ends_4_april_2027_and_day_changes(self):
        self.assertEqual(pkt("2027-03-30T07:30", "Australia/Sydney"), "Tue 01:30")  # AEDT, UTC+11
        self.assertEqual(pkt("2027-04-06T07:30", "Australia/Sydney"), "Tue 02:30")  # AEST, UTC+10
        self.assertEqual(pkt("2026-12-01T08:00", "Australia/Sydney"), "Tue 02:00")

    def test_us_west_lands_in_pakistan_evening(self):
        self.assertEqual(pkt("2026-12-08T07:00", "America/Los_Angeles"), "Tue 20:00")

    def test_gulf_has_no_dst(self):
        self.assertEqual(pkt("2026-12-08T09:00", "Asia/Dubai"), "Tue 10:00")
        self.assertEqual(pkt("2027-07-06T09:00", "Asia/Dubai"), "Tue 10:00")


class Calendar(unittest.TestCase):
    def test_saudi_weekend_is_friday_saturday(self):
        self.assertEqual(S.day_status("SA", date(2026, 12, 4)), "local weekend")   # Friday
        self.assertEqual(S.day_status("SA", date(2026, 12, 5)), "local weekend")   # Saturday
        self.assertIsNone(S.day_status("SA", date(2026, 12, 6)))                   # Sunday works

    def test_uae_weekend_is_saturday_sunday_and_friday_cutoff(self):
        self.assertEqual(S.day_status("AE", date(2026, 12, 13)), "local weekend")  # Sunday
        a, b = S.window("AE", "founder", "primary", date(2026, 12, 11))           # Friday
        self.assertLessEqual(b.strftime("%H:%M"), "11:30")

    def test_public_holiday_and_blackout(self):
        self.assertIn("holiday", S.day_status("US", date(2027, 1, 18)))           # MLK Day
        self.assertIn("Christmas", S.day_status("GB", date(2026, 12, 23)))        # blackout
        self.assertIn("holiday", S.day_status("AE", date(2026, 12, 2)))           # UAE National Day

    def test_ramadan_windows_and_end_blackout(self):
        a, b = S.window("SA", "founder", "primary", date(2027, 2, 15))
        self.assertEqual(a.strftime("%H:%M"), "10:00")
        self.assertIsNotNone(S.day_status("AE", date(2027, 3, 3)))                 # last 10 days blackout

    def test_business_days_skip_weekend_and_holiday(self):
        # Thu 14 Jan 2027 + 4 US business days skips the weekend and MLK Day (Mon 18 Jan)
        self.assertEqual(S.add_business_days("US", date(2027, 1, 14), 4), date(2027, 1, 21))


class Lookups(unittest.TestCase):
    def test_region_and_unknown_region(self):
        self.assertEqual(str(S.tz_for("US", "CA")[0]), "America/Los_Angeles")
        self.assertEqual(str(S.tz_for("US", "Houston")[0]), "America/Chicago")
        self.assertEqual(str(S.tz_for("US", "")[0]), "America/Denver")
        self.assertEqual(S.country_code("UAE"), "AE")
        self.assertEqual(S.country_code("UK-SCO"), "GB")

    def test_roles(self):
        self.assertEqual(S.role_for("Founder & perfumer"), "founder")
        self.assertEqual(S.role_for("Head of Marketing"), "manager")
        self.assertEqual(S.role_for(""), "founder")


class Planning(unittest.TestCase):
    def test_plan_respects_cap_gap_and_blocks(self):
        leads = [{"country": "US", "state": "NY", "email": f"a{i}@x.com"} for i in range(40)]
        leads += [{"country": "DE", "email": "b@x.de"}, {"country": "Narnia", "email": "c@x.zz"}]
        slots, skipped = Planner(S, cap=30, seed=1).plan(leads, date(2027, 1, 12))
        e1 = [s for s in slots if s.step == "E1"]
        self.assertEqual(len(e1), 40)
        self.assertEqual(len(skipped), 2)
        per_day = {}
        for s in slots:
            k = s.when.astimezone(PKT).date()
            per_day[k] = per_day.get(k, 0) + 1
        self.assertLessEqual(max(per_day.values()), 30)
        times = sorted(s.when.astimezone(timezone.utc) for s in slots)
        gaps = [(b - a).total_seconds() / 60 for a, b in zip(times, times[1:])]
        self.assertGreaterEqual(min(gaps), 4)
        for s in e1:  # every first email inside 07:00-08:30 New York time on a business day
            self.assertTrue("07:00" <= s.when.strftime("%H:%M") < "08:30")
            self.assertIsNone(S.day_status("US", s.when.date()))

    def test_tier_a_gets_three_followups(self):
        slots, _ = Planner(S, seed=2).plan([{"country": "GB", "tier": "A", "email": "a@b.co.uk"}], date(2027, 1, 12))
        self.assertEqual([s.step for s in slots], ["E1", "E2", "E3", "E4"])

    def test_windows_table_has_all_countries(self):
        rows = windows_table(S, date(2026, 12, 8))
        self.assertEqual(len(rows), 2 * len(S.cfg["countries"]))


if __name__ == "__main__":
    unittest.main()
