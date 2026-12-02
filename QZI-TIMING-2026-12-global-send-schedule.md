# QZI Labs: Global Cold Email Timing (sending from Pakistan)

**Prepared:** 1 Dec 2026 · **Sender time zone:** Pakistan (PKT, UTC+5, no daylight saving)
**Built from:** your send logs and Gmail (412 logged sends with Gmail IDs, every reply thread), the strategy report (`QZI-STRATEGY-2026-12-cold-email-system.md`), and current research (sources at the end).
**Tools built:** `tools/send-scheduler/` (scheduler + tests) and a live "Who to email right now" panel on your [status page](https://claude.ai/artifact/95sfVyGysTNpA41Zc23L7U).

**Labels:** **Evidence** = measured data (yours or a published study). **Hypothesis** = a reasoned guess to test. Every window below is one or the other, and section G says which.

---

## 0. The short version

- **Your emails have been arriving at the wrong time.** I decoded the send time of 412 logged emails from their Gmail IDs and matched 137 of them to a country. **About 63% arrived before 8am or after 5pm in the recipient's own time, and about 1 in 5 arrived on their weekend.** The sends were bunched at 01:00, 08:00–09:00, 12:00–15:00 and 22:00 Pakistan time, whatever country the recipient was in.
- **What the evidence says works:** the email should be waiting at the top of the inbox when the person starts their day. The biggest dataset measured in the recipient's own time (Smartlead, 850 million emails) peaks at **7am**, stays strong from **6 to 10am**, and drops after 11am. Saleshandy (30 million) found **Tuesday 9–10am local** best. Belkins found mornings best and **founders and owners reply more than any other job level**.
- **Your rule from now on:** founders get the email **07:00–08:30 their time**, marketing managers **08:30–10:00**, follow-ups go **early afternoon**, **Tuesday to Thursday** when you have a choice, never on their weekend.
- **That gives you a natural day in Pakistan:** Gulf 09:30–12:00 · Turkey 10:00–11:30 · France 11:30–13:00 · UK 12:00–13:30 · Ghana 12:30–14:00 · US East 17:00–18:30 · US West 20:00–21:30 · Australia 01:00–02:30 (use Gmail's Schedule send before bed).
- **Clocks change in 2027:** US and Canada on 14 Mar, UK and Europe on 28 Mar, Sydney on 4 Apr, then back in Oct and Nov. The scheduler and the status page adjust by themselves. Every Pakistan time in this report is computed, not hand-converted.
- **Keep timing in proportion.** In Smartlead's data the best hour gets about 1.6 times the replies of a 4pm send, and the day of the week barely matters (0.82% to 0.91%). Good timing helps. It will not fix a weak offer, wrong targets or spam-folder delivery. Those come first (see the strategy report).

---

## 1. History audit (timing only)

The full business audit is in `QZI-STRATEGY-2026-12-cold-email-system.md`. A correction to the prompt still applies: it was not ~200 emails but roughly 2,700+ emails to about 2,500+ brands since 29 Aug 2026.

**What your own data shows about timing**

| Finding | Evidence | What it means |
|---|---|---|
| Sends ignored the recipient's clock | 137 sends matched to a country: 40 before 08:00, 19 from 17:00 to 20:00 and 21 after 20:00 local; 26 on Sat/Sun | Most emails sat under a pile of newer mail by the time the person opened their inbox |
| Sends were batched by your working hours | Pakistan send hours: 01:00 (40), 08:00–09:00 (122), 12:00–15:00 (105), 19:00 (34), 21:00–23:00 (97) | The schedule followed when the sessions ran, not when buyers read |
| Bursts | 232 on 11 Sep; 137 follow-ups on 28 Nov; ~50 a day now | Spam-like pattern; timing gains are lost if mail lands in spam |
| Positive replies came later, outside office hours | Puzzle Parfum: sent Wed 11:07 Istanbul, reply same day 18:46. Spiritum Paris: sent Wed 09:08 Paris, reply Sat 12:00. Universal Soul (UK): sent Fri 15:36, reply Sat 22:35. Kierin NYC replied weekday afternoons and evenings | Owner-run brands **read in the morning and decide later**, often evenings or weekends. Arrival time still matters: it decides whether the email is seen at all |
| Auto-replies arrive instantly | Several "we received your message" replies within the same minute as your send | Never count these as engagement |

**Keep:** sending only to verified, published addresses; one follow-up; short emails.
**Change:** send by the recipient's clock, not yours; spread sends through the Pakistan day; cap at 30 a day per inbox.

**Also found while checking the threads:** Selenna at Scent of Africa wrote on **Tue 17 Nov at 10:23 (Accra time)**. That is after your proposal and one day before the promised demo date. Open that thread.

---

## A. Global market priority ranking

Ranked on: proven replies from your own outreach, fragrance market size and spend, how reachable owners are by email, the legal position for cold B2B email, English, and how the time zone fits your working day. Market-size figures come from vendor reports that disagree, so the rank is a judgment, not a measurement.

| Rank | Market | Why | Watch out for | Tier |
|---|---|---|---|---|
| 1 | **United States** | Largest fragrance market (about a quarter of global sales in one estimate); biggest pool of independent DTC brands; 2 clients and the ONE Fragrance House "yes" came from here; opt-out law (CAN-SPAM) | Four time zones; heavily emailed market | 1 |
| 2 | **United Arab Emirates** | Described as the world's top per-capita fragrance spender; dense oud and niche DTC scene; English email is normal; 1 hour from Pakistan; Ramadan creative is planned in Dec–Jan | Owners also prefer WhatsApp; check local rules before scaling | 1 |
| 3 | **United Kingdom** | About 5.6% of global fragrance sales in one estimate; strong indie perfume scene; Universal Soul replied; easy hours (their morning is your midday) | Email only limited companies and LLPs (PECR) | 1 |
| 4 | **Saudi Arabia** | Very high fragrance spending, huge oud culture, large DTC brands, Ramadan peak | Sunday–Thursday week; Arabic preferred; fewer published emails | 1 |
| 5 | **France** | Home of niche perfumery; Spiritum Paris said yes | Write in French where possible; long lunch | 2 |
| 6 | **Turkey** | Puzzle Parfum said yes and loved the film; growing niche scene; 2 hours behind Pakistan | Check the merchant opt-out rule before scaling | 2 |
| 7 | **Kuwait, Qatar** | High spending, gift culture | Small number of brands; Sunday–Thursday week | 2 |
| 8 | **Canada** | English, DTC brands | CASL: only addresses they published, relevant to their role | 2 |
| 9 | **Australia** | Strong indie scene, English | Their morning is your 01:00–03:00; Spam Act inferred-consent rules | 2 |
| 10 | **Ghana, Nigeria** | Your award-winning client (Maison Yusif) and a live proposal (Scent of Africa) are here | Smaller budgets; payments | 3 |
| 11 | **Bahrain, Oman** | Gulf spending, few brands | Small | 3 |
| — | Germany, Austria, Italy, Spain | Real markets, but cold B2B email generally needs consent | **Not by cold email** | — |
| — | India, Brazil | Big markets, but low spend per buyer (India under $3 per person a year in one estimate) or Portuguese-first | Not a priority | — |
| — | Pakistan | Your home market | WhatsApp, not email | — |

---

## B. Business-owner routine analysis

**What is evidence and what is a hypothesis:** the morning peak and the founder/owner reply advantage are measured (Smartlead, Saleshandy, Belkins). How each role spends its day is a hypothesis, drawn from those studies, your own reply times and common work patterns.

| Decision-maker | Typical day (hypothesis) | When to land in the inbox |
|---|---|---|
| **Founder-perfumer / small brand owner** (1–5 people) | Checks the phone first thing; then production, packing, Instagram, wholesale. Admin and "opportunities" are read in quiet moments: early morning, evening, weekend. Your positive replies fit this | **07:00–08:30 local.** Be on top at the first scan. They may reply that evening or at the weekend |
| **DTC founder-operator** (5–20 people) | Early inbox scan, then ads, stock and calls. Decides fast when a launch is close | **07:00–08:30 local**, Tue–Thu |
| **Marketing / brand manager** (company with a team) | At the desk from about 08:30–09:00; morning inbox block; meetings late morning and afternoon | **08:30–10:00 local**; follow-up 13:30–14:30 |
| **Agency owner / media buyer** | Early client reporting, then calls | **08:00–09:30 local**, Tue–Thu |

**Country work patterns that change the timing**

| Market | Pattern | Effect on timing |
|---|---|---|
| US, Canada | Mon–Fri; early starters on the East Coast; four time zones | Send by state. With no state, aim at Mountain time so the email lands between 06:00 Pacific and 10:30 Eastern |
| UK | Mon–Fri, 9–5 culture, early inbox checks | Standard windows |
| France | Mon–Fri; long lunch around 12:00–14:00 | Morning 07:30–09:00 (founders) or 09:00–10:30 (managers); follow-up 14:00–15:00, never at lunch |
| UAE | Mon–Fri; Friday is a short day; offices start around 08:30–09:00 | 08:30–10:00 (founders); Friday only until 11:30 |
| Saudi Arabia, Kuwait, Qatar, Bahrain, Oman | **Sunday to Thursday; Friday and Saturday are the weekend** | Sunday is a normal Monday. Never Friday |
| Gulf in Ramadan (about 8 Feb to 8 Mar 2027, estimated) | Shorter days (UAE private sector 2 hours less; Saudi about 6 hours a day for Muslim staff); the busiest perfume sales period | Send 10:00–11:30 local; pitch Ramadan work before it starts; skip the last 10 days and Eid |
| Turkey | Mon–Fri, offices start around 09:00 | 08:00–09:30 (founders) |
| Ghana, Nigeria | Mon–Fri, early starts | 07:30–09:00 (founders) |
| Australia | Mon–Fri | 07:00–08:30 local, which is 01:00–02:30 in Pakistan: use Schedule send |

---

## C. Optimal email sending schedule

**The rule**
1. First email: in the role's **primary window**, recipient's local time.
2. Days: any local business day; **Tue, Wed, Thu first** when you have a choice. Monday is fine. Friday only in the morning (Western markets and the UAE), never in Saudi Arabia, Kuwait, Qatar, Bahrain or Oman.
3. Spread sends **4–11 minutes apart**, **max 30 a day** per inbox (follow-ups included).

**Pakistan-time tables.** Computed with the IANA time-zone database. "(next day)" means the Pakistan date is one day after the local date. "(night before)" means the slot is in the early hours in Pakistan, before your working day.

**Now: 1 Dec 2026 to 13 Mar 2027**

| Market | UTC offset | Founder, local | Founder, PKT | Manager, local | Manager, PKT | Follow-up, local | Follow-up, PKT |
|---|---|---|---|---|---|---|---|
| US East | UTC-5 | 07:00–08:30 | 17:00–18:30 | 08:30–10:00 | 18:30–20:00 | 12:30–13:30 | 22:30–23:30 |
| US Central | UTC-6 | 07:00–08:30 | 18:00–19:30 | 08:30–10:00 | 19:30–21:00 | 12:30–13:30 | 23:30–00:30 |
| US, state unknown | UTC-7 | 07:00–08:30 | 19:00–20:30 | 08:30–10:00 | 20:30–22:00 | 12:30–13:30 | 00:30–01:30 (next day) |
| US West | UTC-8 | 07:00–08:30 | 20:00–21:30 | 08:30–10:00 | 21:30–23:00 | 12:30–13:30 | 01:30–02:30 (next day) |
| Canada East | UTC-5 | 07:00–08:30 | 17:00–18:30 | 08:30–10:00 | 18:30–20:00 | 12:30–13:30 | 22:30–23:30 |
| Canada West | UTC-7 | 07:00–08:30 | 19:00–20:30 | 08:30–10:00 | 20:30–22:00 | 12:30–13:30 | 00:30–01:30 (next day) |
| United Kingdom | UTC+0 | 07:00–08:30 | 12:00–13:30 | 08:30–10:00 | 13:30–15:00 | 12:30–13:30 | 17:30–18:30 |
| France | UTC+1 | 07:30–09:00 | 11:30–13:00 | 09:00–10:30 | 13:00–14:30 | 14:00–15:00 | 18:00–19:00 |
| Turkey | UTC+3 | 08:00–09:30 | 10:00–11:30 | 09:00–10:30 | 11:00–12:30 | 13:30–14:30 | 15:30–16:30 |
| UAE | UTC+4 | 08:30–10:00 | 09:30–11:00 | 09:00–10:30 | 10:00–11:30 | 13:30–14:30 | 14:30–15:30 |
| Saudi Arabia | UTC+3 | 08:30–10:00 | 10:30–12:00 | 09:00–10:30 | 11:00–12:30 | 13:30–14:30 | 15:30–16:30 |
| Kuwait | UTC+3 | 08:30–10:00 | 10:30–12:00 | 09:00–10:30 | 11:00–12:30 | 13:30–14:30 | 15:30–16:30 |
| Qatar | UTC+3 | 08:30–10:00 | 10:30–12:00 | 09:00–10:30 | 11:00–12:30 | 13:30–14:30 | 15:30–16:30 |
| Ghana | UTC+0 | 07:30–09:00 | 12:30–14:00 | 08:30–10:00 | 13:30–15:00 | 13:00–14:00 | 18:00–19:00 |
| Nigeria | UTC+1 | 07:30–09:00 | 11:30–13:00 | 08:30–10:00 | 12:30–14:00 | 13:00–14:00 | 17:00–18:00 |
| Australia, Sydney/Melbourne | UTC+11 | 07:00–08:30 | 01:00–02:30 (night before) | 08:30–10:00 | 02:30–04:00 (night before) | 12:30–13:30 | 06:30–07:30 (night before) |
| Australia, Brisbane | UTC+10 | 07:00–08:30 | 02:00–03:30 (night before) | 08:30–10:00 | 03:30–05:00 (night before) | 12:30–13:30 | 07:30–08:30 |

**After the 2027 clock changes (only the rows that move)**

| Period | Market | Founder, PKT | Manager, PKT | Follow-up, PKT |
|---|---|---|---|---|
| From 14 Mar 2027 | US East, Canada East | 16:00–17:30 | 17:30–19:00 | 21:30–22:30 |
| From 14 Mar 2027 | US Central | 17:00–18:30 | 18:30–20:00 | 22:30–23:30 |
| From 14 Mar 2027 | US, state unknown | 18:00–19:30 | 19:30–21:00 | 23:30–00:30 |
| From 14 Mar 2027 | US West | 19:00–20:30 | 20:30–22:00 | 00:30–01:30 (next day) |
| From 28 Mar 2027 | United Kingdom | 11:00–12:30 | 12:30–14:00 | 16:30–17:30 |
| From 28 Mar 2027 | France | 10:30–12:00 | 12:00–13:30 | 17:00–18:00 |
| From 4 Apr 2027 | Australia, Sydney/Melbourne | 02:00–03:30 (night before) | 03:30–05:00 (night before) | 07:30–08:30 |
| From 3 Oct 2027 | Australia, Sydney/Melbourne | back to 01:00–02:30 | back to 02:30–04:00 | back to 06:30–07:30 |
| From 31 Oct 2027 | United Kingdom, France | back to the "Now" table | | |
| From 7 Nov 2027 | US, Canada | back to the "Now" table | | |

Gulf, Turkey, Ghana, Nigeria and Brisbane never change. **Canada West (British Columbia) no longer changes either:** the current time-zone database (2026e) keeps it on UTC-7 all year, so it stays at 19:00–20:30 PKT for founders. You don't need to remember any of this: `python3 qzi_schedule.py windows --date 2027-03-16` prints the table for any date, and the status page converts live.

---

## D. Follow-up schedule

| Step | When | Window | Who |
|---|---|---|---|
| Email 1 | Day 0 | Primary (morning) | Everyone |
| Email 2 | **+4 local business days** | **Secondary (early afternoon)**, see the "Follow-up" column | Everyone |
| Email 3 | +11 local business days | Primary (morning) | Tier A only |
| Email 4 | +20 local business days | Secondary | Tier A only |

- "Business days" skip that country's weekend, public holidays and blackout periods. A Saudi follow-up 4 days after a Wednesday goes out the next Tuesday, not on Sunday +4 calendar days.
- Switching the follow-up to the early afternoon is a **hypothesis**: it meets the person at a different inbox moment from the first email. It is the first thing to test once volume allows (section I).
- Replies come back to you at the recipient's evening or weekend (your evidence). Reply within 4 of **your** working hours; when they wrote at their weekend, answer so your reply lands at the start of their next business day (the scheduler's primary window works for that too).

---

## E. Industry-specific recommendations

| Segment | Timing difference | Evidence level |
|---|---|---|
| Independent perfume and grooming brands (owner-run) | Founder window 07:00–08:30. Expect replies in their evening or weekend | Evidence (studies + your replies) |
| Brands with a marketing team | Manager window 08:30–10:00; avoid Monday morning backlog (start Tue) | Hypothesis |
| Ad agencies | 08:00–09:30, Tue–Thu | Hypothesis |
| Gulf fragrance houses | Pitch Ramadan and Eid work **before 15 Jan**; during Ramadan send 10:00–11:30 only; skip the last 10 days and Eid | Calendar fact + hypothesis on hours |
| Western fragrance brands | Black Friday to Christmas is their busiest selling period; blackout 21 Dec–4 Jan; pitch Valentine's in early Jan, Mother's Day (UK 7 Mar, US 9 May) in Feb–Mar, Christmas gifting in Aug–Sep | Calendar fact |

**By email type (hypotheses to test)**
- Short personalised first email: the primary window. It is read on a phone at the first scan.
- Email with a portfolio link: the primary window still, but the film is often watched later on a laptop. Make the link page load fast on a phone.
- Detailed proposal (after a yes): land it 08:30–10:00 local on Tue or Wed, when they have time to read and forward it.

---

## F. Times to avoid

| Avoid | Why |
|---|---|
| Their weekend: Sat–Sun (US, UK, Europe, UAE, Turkey, Africa, Australia); **Fri–Sat** (Saudi Arabia, Kuwait, Qatar, Bahrain, Oman) | Weekend sends underperformed in several studies; a Monday pile buries them |
| Before 06:30 and after 17:00 local | Buried under newer mail by morning (63% of your past sends) |
| Friday after 12:00 (West); Friday after 11:30 (UAE) | End-of-week triage |
| France 12:00–14:00 | Lunch |
| Public holidays (checked automatically): e.g. UAE 2–3 Dec, Qatar 18 Dec, Christmas, New Year, MLK Day 18 Jan, Saudi Founding Day 22 Feb, Kuwait 25–26 Feb, Eid al-Fitr ~9–11 Mar 2027, Good Friday and Easter Monday 26 and 29 Mar 2027 | Closed offices |
| **21 Dec 2026 – 4 Jan 2027** in all Western markets and Ghana/Nigeria | Holidays, full inboxes |
| **27 Feb – 14 Mar 2027** in the Gulf (estimated) | Last 10 days of Ramadan and Eid |
| Thanksgiving week (22–26 Nov 2027) | US holiday and Black Friday |
| Sending to all time zones at once | Unnatural pattern; harms deliverability |

---

## G. Confidence and evidence

| Recommendation | Evidence | Confidence |
|---|---|---|
| Land emails in the recipient's morning | Smartlead (850M, recipient-local): peak 7am, 6–10am strong, drop after 11am; Saleshandy (30M): Tue 9–10am local; Belkins (7.5M): 8am–noon best; Whali: 9:30–11:30 | **High** for "morning beats afternoon and evening"; **Medium** for the exact hour |
| Founders 07:00–08:30, managers 08:30–10:00 | Studies above + Belkins (founders/owners reply most) + your reply times | **Medium** |
| Tue–Thu preferred | Belkins (Wed/Thu), Saleshandy (Tue), but Smartlead finds day barely matters (0.82–0.91%) | **Low–Medium**: a tie-breaker, not a rule |
| No weekend sends | Lemlist and Warmysender report lower weekend reply rates; Belkins' Sunday data is too small to read | **Medium** |
| Follow-ups in early afternoon | No direct study | **Hypothesis** |
| Gulf windows and Sunday–Thursday week | Official working weeks; Ramadan hour rules (UAE −2h, Saudi 6h) | **High** for days; **Hypothesis** for the exact hour |
| France lunch avoidance | Work culture | **Hypothesis** |
| Country rankings | Vendor market reports (they disagree) + your own replies + law | **Medium**: judgment |

**Limitations:** most published studies come from email-tool vendors measuring their own customers, mostly US B2B software buyers, not perfume founders. Only Smartlead clearly reports recipient-local time. Your own data is small: 137 sends matched to a country and 3 timed positive replies. Treat the schedule as the starting point, not the answer.

---

## H. Global scheduling blueprint

**Your Pakistan working day (winter times; the status page and scheduler adjust after clock changes)**

| PKT | Send to | Notes |
|---|---|---|
| 09:30–11:00 | UAE founders | Mon–Fri; Friday until 12:30 PKT |
| 10:00–11:30 | Turkey founders | |
| 10:30–12:00 | Saudi, Kuwait, Qatar founders | **Sun–Thu** |
| 11:30–13:00 | France and Nigeria founders | |
| 12:00–13:30 | UK founders | |
| 12:30–14:00 | Ghana founders | |
| 13:30–15:00 | UK managers | |
| 14:30–16:30 | Gulf follow-ups | |
| 17:00–18:30 | US East and Canada East founders | |
| 19:00–20:30 | US with unknown state | |
| 20:00–21:30 | US West founders | |
| 22:30–23:30 | US East follow-ups | |
| 01:00–02:30 | Australia | **Gmail Schedule send** before you sleep |

**How the system works (built and tested):**
1. **Lead data:** each lead needs `country` and, for the US, Canada and Australia, `state` or `city`; add `role` (founder, manager, agency) and `tier` (A/B). Missing role defaults to founder; missing US state uses the "middle" time zone.
2. **Plan:** `python3 tools/send-scheduler/qzi_schedule.py plan --in leads.csv --start 2026-12-02 --out plan.csv`. Every lead gets a slot: local time, Pakistan time and UTC, plus follow-ups. It skips weekends, holidays (including estimated Eid), blackouts, consent-only countries and unknown countries, keeps 4–11 minutes between sends and never more than 30 a day.
3. **Daily view:** `python3 tools/send-scheduler/qzi_schedule.py now` prints who is in a window right now. The "Who to email right now" panel on your status page shows the same thing live.
4. **Send:** by hand or with Gmail's **Schedule send** at the planned time. Night slots (Australia, US West follow-ups) are always scheduled, never sent live.
5. **Change the rules in one place:** `tools/send-scheduler/send_windows.json`. Update the Ramadan dates when the moon-sighting announcement comes.
6. **Never** automate sending from this tool. It plans; you send. Nothing goes out without you.

**Deliverability fit**
- The Pakistan-day rhythm above spreads 30 emails across about 12 hours. That looks like a real person working, not a script.
- Cap 30 a day per inbox; follow-ups count. Gmail's own sending limits are far higher, but reputation, not the limit, is the constraint.
- Keep SPF, DKIM, DMARC, the opt-out line and a postal address (strategy report, section 14). Timing gains vanish if mail lands in spam.
- Bounce rate is 2.6% this week (status page). Verify addresses before sending; stay under 2%.

---

## I. Testing framework

**Measure positive replies, not opens.** Opens are unreliable (Apple Mail pre-loads images).

**Track per send** (add these columns to `QZI-tracker-v3.csv`): `local_send_time`, `local_weekday`, `pkt_send_time`, `window` (primary/secondary), `step`, `reply_time_local`, `reply_type`.

**Be honest about sample size.** Timing effects are small, so a timing test needs a lot of sends:

| Compare | Sends needed per version (95% confidence, 80% power) |
|---|---|
| 2% vs 3% positive replies | ~3,800 |
| 2% vs 4% | ~1,140 |
| 3% vs 6% | ~750 |

At 30 a day, that is months per test. So:
1. **Fix offer, targeting and deliverability first.** They move results far more than timing.
2. **Then run one timing test at a time**, splitting randomly within the same country and week:
   - Test 1: founders 07:00–08:30 vs 12:30–13:30 local (first emails).
   - Test 2: follow-up in the morning vs early afternoon.
   - Test 3: Tue–Thu vs Mon/Fri.
   - Test 4 (Gulf): Sunday vs Tuesday–Wednesday.
3. **Read results quarterly.** Call a winner only at ~300+ sends per version and about 3 times the positive replies. Otherwise keep the default.
4. **Every month,** look at when replies arrive (local time and weekday). If owners keep replying at weekends, test sending Thursday afternoon so the email is fresh for their weekend reading. This is a hypothesis from your own three replies.

---

## J. Final execution plan

| When | Do |
|---|---|
| **Today** | Open the Scent of Africa thread (Selenna wrote 17 Nov). Use the status page's "Who to email right now" panel before every send session |
| **This week** | Stop sending at fixed Pakistan hours. Add `state/city`, `role` and `tier` to new leads. Run `plan` for each batch. Send at the planned PKT times; use Schedule send for night slots |
| **By 15 Jan** | Gulf Ramadan pitches go out (Ramadan expected around 8 Feb). Western brands get Valentine's and Mother's Day pitches from 5 Jan (after the holiday blackout) |
| **Mid-Feb** | Update the Ramadan and Eid dates in `send_windows.json` when they are announced |
| **14 Mar, 28 Mar, 4 Apr** | Nothing to do: the tools adjust. Check the status page shows the new times |
| **Monthly** | Review reply times by local hour and weekday in the tracker |
| **After the offer and domain fixes are in place** | Start test 1 (section I) |

---

## Sources

Timing studies
- [Smartlead: best time of day to send cold email (recipient local time)](https://www.smartlead.ai/benchmarks/best-time-of-day-to-send-cold-email)
- [Smartlead: State of Cold Email 2026](https://www.smartlead.ai/benchmarks)
- [Belkins: best time to send B2B emails (2026 study)](https://belkins.io/blog/best-time-to-send-email)
- [Belkins: B2B cold email response rates (2026 study)](https://belkins.io/blog/cold-email-response-rates)
- [Saleshandy: 30.31 million cold emails analysed (2026)](https://www.saleshandy.com/blog/cold-email-statistics)
- [Whali: best time to send cold emails (2026)](https://whali.com/blog/best-time-to-send-cold-emails)
- [Warmysender: cold email timing study](https://warmysender.com/blog/posts/cold-email-timing-study-best-days-hours-b2b-outreach)
- [Lemlist: best day to send emails](https://lemlist.com/blog/best-day-to-send-emails)
- [Instantly: best time to send cold email](https://instantly.ai/blog/best-time-to-send-cold-email/)
- [Growigami: 9 timing studies compared](https://growigami.com/blog/best-time-to-send-email)

Email behaviour
- [Litmus: email client market share](https://www.litmus.com/email-client-market-share)
- [Clean Email: mobile email statistics](https://clean.email/blog/insights/mobile-email-statistics-report)

Gulf working week and Ramadan
- [Gulf News: UAE Ramadan private-sector hours](https://gulfnews.com/uae/ramadan/uae-announces-ramadan-working-hours-for-private-sector-2-1.500044874)
- [Middle East Briefing: Ramadan in the UAE and Saudi Arabia](https://www.middleeastbriefing.com/news/ramadan-2026-in-the-uae-and-saudi-arabia-compliance/)
- [Qatar Ramadan working hours](https://qataralive.com/ramadan-2026-working-hours-qatar-guide/)
- [Saudi Arabia working days and weekend guide](https://chameleon-interactive.com/2024/10/06/how-saudi-arabias-sunday-to-thursday-workweek-impacts-global-business-relations/)
- [UAE Saturday–Sunday weekend explained](https://www.startdxb.ae/article/the-weekend-in-uae-2026-saturday-sunday-schedule-explained)
- [Gulf News: Ramadan 2027 expected dates](https://gulfnews.com/uae/ramadan/when-is-ramadan-2027-the-expected-date-moon-sighting-and-eid-explained-1.500630523)
- [Khaleej Times: Ramadan and Eid 2027 likely dates](https://www.khaleejtimes.com/uae/ramadan-eid-al-fitr-eid-al-adha-2027-likely-dates)

Fragrance markets
- [Scento: fragrance market statistics 2026](https://www.scento.com/blog/fragrance-market-statistics-2026-size-growth-consumer-trends)
- [GMI: fragrance product market outlook](https://www.gminsights.com/industry-analysis/fragrance-product-market)
- [Ken Research: global fragrance and perfume market](https://www.kenresearch.com/industry-reports/global-fragrance-and-perfume-market)

Time zones and holidays: IANA time-zone database (Python `zoneinfo`) and the `holidays` Python library (Islamic holidays marked as estimates). Law: see the sources in the strategy report.

**Caveats:** timing studies are vendor data, mostly from software sales, measured in different ways. Gulf working-week and Ramadan sources are mostly secondary guides; confirm with the official ministry announcements before each Ramadan. Market-size figures disagree between publishers.
