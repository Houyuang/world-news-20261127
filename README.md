[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Houyuang/world-news-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Houyuang/world-news-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD ON 27 NOVEMBER 2026 — one day's world news in one image

Entry for make.fun's **news-image-20261127** competition ("Sum up
27 November's world news in one image").

## What the image shows

A one-page newspaper front page for **Friday 27 November 2026**:
a dated masthead ("12 verified stories · 6 regions · one day"), a
dotted-grid world map, a lead story, ten grid stories and a closing
wire strip — 12 stories in all, each with a region label and an
OFFICIAL (sourced to an official body's own release/disclosure) or
REPORTED (as reported by the cited outlets) tag.

1. **Thanksgiving storm batters the US East Coast** (lead) — a nor'easter
   left 900,000+ homes and businesses without power and 400+ flights
   cancelled, as reported on 27 Nov; Macy's Thanksgiving Day Parade
   postponed until Saturday for the first time in its history.
2. **Trump: Putin "would like to make a deal"** — Trump says Putin wants
   a deal to end the Ukraine war and could attend the Miami G20.
3. **NZ coalition falls one seat short** — final official count: ruling
   coalition 65 of 130 seats; PM Luxon needs the Opportunity Party.
4. **Strikes kill 10 in Gaza; drones hit Kuwait** — Israeli strikes kill
   10 in Gaza; Iranian drones kill two Italian technicians in Kuwait.
5. **Congo Ebola cases pass 12,000** — government data reported
   worldwide on 27 Nov: 12,021 confirmed cases, 5,904 deaths.
6. **Stocks rise as AI trade rebounds** — Brent crude tops $96 a barrel,
   gold nears $3,570 an ounce, Stoxx 600 up 1.7%.
7. **EU deadlocked on 2028–34 budget** — no agreement on the €1.6tn
   budget; 24 member states back the Ukraine loan proposal.
8. **Rocket Lab flies its 101st Electron** — Synspective radar satellite
   launched from New Zealand; 22 missions in 2026, a company record.
9. **Argentina bars state money-printing** — a ban on the central bank
   financing government spending is approved.
10. **SAP plans 10,000+ job cuts for AI era** — at least 10,000 roles to
    go in an AI-driven reshaping.
11. **Cargo ship sinks off Cuba** — one crew member dead, three missing.
12. **FIFA confirms cyberattack breach** — FIFA discloses a criminal
    cyberattack accessed personal and business information.

Every story was verified against a source page carrying a 27 November
2026 publication date or dateline before inclusion. Two items are
worded with deliberate care on the image: the Thanksgiving storm peaked
on 26 Nov US time, so the image says its impact figures are "as
reported on 27 Nov"; the Congo Ebola figures were released on 26 Nov
and reported worldwide on 27 Nov, so the image says "government data
reported worldwide on 27 Nov".

## Files

- `entry.png` — the entry image (1024×1024 PNG, under 1 MiB).
- `gen_image.py` — the generator that draws `entry.png` programmatically
  with PIL (masthead, dotted world map from an embedded coarse landmass
  grid, story grid). Re-running it reproduces the image.
- `main.py` — the competition program (Python 3.13, standard library
  only): copies `entry.png` to `/output/entry.png`
  (`MAKEFUN_OUTPUT_DIR` overrides the output directory outside the
  grader's container).
- `LICENSE` — MIT.

## Sources

- Thanksgiving storm — Channel NewsAsia (Reuters copy):
  https://www.channelnewsasia.com/world/thanksgiving-weather-storms-us-power-flights-6585971
  and AP via WVLT:
  https://www.wvlt.tv/2026/11/26/severe-weather-across-us-expected-complicate-thanksgiving-travel/
- Trump–Putin — Deccan Chronicle world page:
  https://www.deccanchronicle.com/world
- NZ final count — Reuters:
  https://www.reuters.com/world/asia-pacific/new-zealands-ruling-coalition-falls-just-short-majority-final-election-count-2026-11-27/
  ; RNZ:
  https://www.rnz.co.nz/news/politics_election-2026/2820329/election-2026-final-results-coalition-loses-majority-another-election-possible
  ; Nikkei Asia:
  https://asia.nikkei.com/politics/new-zealand-ruling-coalition-misses-majority-as-election-results-announced
- Middle East — Deccan Chronicle world page:
  https://www.deccanchronicle.com/world
- DR Congo Ebola — Daily Pioneer:
  https://dailypioneer.com/world/ebola-outbreak-in-congo-reaches-12000-cases
  ; ET Healthworld:
  https://health.economictimes.indiatimes.com/news/industry/congos-ebola-cases-exceed-12000-as-responders-struggle-to-contain-outbreak/136206839
- Markets & SAP — Bloomberg Markets Wrap via swissinfo:
  https://www.swissinfo.ch/eng/stocks-rise-with-nasdaq-futures,-treasuries-fall:-markets-wrap/92446051
  ; The Economic Times:
  https://economictimes.indiatimes.com/epaper/delhicapital/2026/nov/27/et-market/global-stocks-rise-as-ai-trade-rebounds/articleshow/136203251.cms
- EU budget — AppiSToS world feed: https://www.appistos.gr/en/diethni.html
  ; The Standard Morning Recap:
  https://www.thestandard.com.hk/news/article/349809/Morning-Recap-November-27-2026
- Rocket Lab — Space & Defense:
  https://spaceanddefense.io/rocket-lab-completes-101st-electron-launch-sets-annual-mission-record/
- Argentina — The Economic Times world page:
  https://economictimes.indiatimes.com/news/international
  ; News Media House: https://www.newsmediahouse.com/section/world/
- Cuba ship — Deccan Chronicle world page:
  https://www.deccanchronicle.com/world
- FIFA cyberattack — MyKhel Sports Bulletin November 27:
  https://www.mykhel.com/news/sports-bulletin-november-27-brar-makes-test-debut-india-a-exit-rising-stars-asia-cup-gukesh-conti-460201.html
