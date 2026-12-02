# QZI send scheduler

Plans WHEN to send each cold email: in the recipient's local time and in Pakistan time (PKT), with daylight saving, local weekends (Fri–Sat in Saudi Arabia, Kuwait, Qatar, Bahrain, Oman), public holidays, blackout periods, a daily cap and 4–11 minute gaps. **It never sends anything.**

Reasoning and evidence: `QZI-TIMING-2026-12-global-send-schedule.md` (repo root).

## Setup
```bash
pip install holidays
```
Python 3.9+ (uses the built-in `zoneinfo`). Without `holidays`, public holidays are not skipped.

## Use
```bash
python3 qzi_schedule.py now                                  # who is in a send window right now
python3 qzi_schedule.py windows --date 2027-03-16            # every market's windows for a date, local and PKT
python3 qzi_schedule.py plan --in leads.csv --start 2027-01-05 --out plan.csv
```
Lead CSV columns: `country` (required, code or name), `state` or `city` (US, Canada, Australia), `role` (founder / manager / agency, default founder), `tier` (A or B), `email`, `brand`.

Keep lead lists with emails out of the repo; put them in a scratch folder.

## Change the rules
Edit `send_windows.json` only: windows by role and country, work days, holidays, blackouts, Ramadan dates (update them when they are announced), daily cap, follow-up spacing.

## Tests
```bash
python3 -m unittest test_qzi_schedule.py
```
