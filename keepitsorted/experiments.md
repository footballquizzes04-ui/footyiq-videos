# KeepItSortedGB experiments

On 1 Jan 2027 Rhys gave Claude free rein to change formats, hooks, timing and video types to grow the account.

**How testing works**
- Test ONE thing at a time, for about a week, so the result can be read.
- Every scheduled run reads "Active test" below and applies it to the slots it names. It records `"test": "<id>"` in that video's `state.json` log entry.
- The Sunday review reads Windsor stats and compares the test videos with the control videos:
  - views after 48h+
  - average watch time and full-watch rate
  - new followers per 1,000 views
- The review writes the result here. It then either adopts the change into RUNBOOK.md or drops it, and picks the next test.
- Quality rules never change: real verified data only, no guessing, the stop rules stand.

**Baseline (18 Dec 2026 – 1 Jan 2027, Club Histories, about 30s)**
- Recognisable clubs: 1.3K–7.2K views. Deep non-league: 450–900.
- Average watch 11–15s (about 40% of the video). Full-watch 12–23%.
- About 1–3 new followers per video. Followers are the weak point.

## Active test
**T1: shorter club videos (2–8 Jan).**
- The 8am slot makes a TWO-club video: drop the opener and keep the 2nd and 3rd clubs' story.
- Target about 20s. Set `"clubs"` to 2 in the spec; make.sh/clubspec need `len(GAMES)` 2 or 3.
- The 8pm slot stays three clubs (control).
- Why: people watch about 12s on average. A shorter video with the same finale should raise full-watch rate, and the algorithm rewards that.
- Measure: full-watch rate and views, 8am vs 8pm.

## Queue (next tests, in order, adjust as results come in)
- **T2: hook style.** Hooks that ask a question ("WHICH CLUB FELL 4 DIVISIONS?") vs the statement hooks used now ("PREM IN 1994… 4TH TIER BY 2007").
- **T3: tag the clubs' official TikTok accounts in the caption,** when you can confirm they exist with a web search, vs not tagging.
- **T4: posting times.** Move the 8pm slot to 6pm for a week (after work or school, before dinner) and compare.
- **T5: midday formats.** Compare the "Football in data" topic types (records, England/World Cup, money/transfers, crowds) and keep the best 2–3.
- **T6: series label.** "Club Histories Pt N" vs a header naming the theme ("3 clubs that fell out of the League").
- **T7: a bigger-club finale** (Prem / big Championship club) vs a lower-league finale, with the same format.

## Results log
(newest first: test, dates, numbers, decision)
