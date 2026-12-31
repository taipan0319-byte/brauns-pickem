# Schedule log

One line per scheduled pre-entry refresh attempted by Claude's own trigger (not GitHub cron).
Format: `UTC fired | who | dispatched? | picks_final_at after | lag from target | note`.

GitHub cron baseline (from the Actions history, 2026-09-10 to 2026-10-06): 19 of 19 scheduled runs late by
3–7 hours; 2 Sunday runs dropped on 2026-09-20. Push/dispatch runs start within ~10 s.

2026-10-11T12:32:39Z | Claude trigger (Sunday) | dispatched yes | 2026-10-11T12:33:24Z | +3.4 min after 7:30 CT | fresh build landed before 8:08 CT | week 5
2026-10-15T22:21:17Z | Claude trigger (Thursday) | dispatched yes | 2026-10-15T22:21:51Z | +1.9 min after 5:20 CT | fresh build landed before 5:52 CT | week 6
2026-10-18T12:35:13Z | Claude trigger (Sunday) | dispatched yes | 2026-10-18T12:35:46Z | +5.8 min after 7:30 CT | fresh build landed before 8:08 CT | week 6
2026-10-22T22:21:10Z | Claude trigger (Thursday) | dispatched yes | 2026-10-22T22:22:02Z | +2.0 min after 5:20 CT | fresh build landed before 5:52 CT | week 7
2026-10-25T12:30:40Z | Claude trigger (Sunday) | dispatched yes | 2026-10-25T12:31:23Z | +1.4 min after 7:30 CT | fresh build landed before 8:08 CT | week 7
2026-10-29T22:21:30Z | Claude trigger (Thursday) | dispatched yes | 2026-10-29T22:22:14Z | +2.2 min after 5:20 CT | fresh build landed before 5:52 CT | week 8
2026-11-01T13:30:47Z | Claude trigger (Sunday) | dispatched yes | 2026-11-01T13:31:32Z | +1.5 min after 7:30 CT | fresh build landed before 8:08 CT | week 8
2026-11-01T17:26:05Z | Claude one-shot (Sun 11:25 CT) | dispatched yes | 2026-11-01T17:26:44Z | no pick changes since 7:31 build | week 8
2026-11-05T23:20:55Z | Claude trigger (Thursday) | dispatched yes (third attempt; first two returned GitHub 502) | 2026-11-05T23:26:27Z | 5.5 | Week 9 build landed 25 min before Grok entry; JAX pick held at 80.8%
2026-11-08T13:31:04Z | Claude trigger (Sunday) | dispatched yes | 2026-11-08T13:31:35Z | 1.5 | Week 9 build landed 36 min before Grok entry, 59 min before London lock; P(first) 69.7% with Thursday in the book
2026-11-12T23:20:49Z | Claude trigger (Thursday) | dispatched yes | 2026-11-12T23:21:25Z | 1.4 | Week 10 build landed 31 min before Grok entry; NYG pick at 53.2%, tightest Thursday of the season
2026-11-15T13:31:16Z | Claude trigger (Sunday) | dispatched yes | 2026-11-15T13:31:50Z | 1.6 | Week 10 build landed 36 min before Grok entry, 58 min before London lock; a 13:11Z build (Grok buffer dispatch) preceded it
2026-11-19T23:20:39Z | Claude trigger (Thursday) | dispatched yes | 2026-11-19T23:21:04Z | 1.4 | Week 11 build landed 31 min before Grok entry; HOU pick at 84.0%
2026-11-22T13:30:46Z | Claude trigger (Sunday) | dispatched yes | 2026-11-22T13:31:21Z | 1.6 | Week 11 build landed 37 min before Grok entry; no London game; Thursday HOU win in the book, P(first) 70.1%
2026-11-25T23:21:08Z | Claude trigger (Wed, one-shot) | dispatched yes | 2026-11-25T23:21:37Z | 1.5 | Thanksgiving week: Week 12 build landed 98 min before the GB@LA 7:00 PM CT kickoff; a 23:05Z build preceded it (Grok or Ryan dispatch); LA 55.6%, CHI 52.3%, DAL, BUF, DEN for Wed-Fri
2026-11-26T23:20:25Z | Claude trigger (Thursday) | dispatched yes | 2026-11-26T23:20:58Z | 0.6 | Thanksgiving: Week 12 build landed 31 min before Grok entry; LA and CHI picks won Wed/Thu noon; PHI@DAL not yet scored; no Grok confirmation of the Wednesday entry on file
2026-11-29T13:31:12Z | Claude trigger (Sunday) | dispatched yes | 2026-11-29T13:31:51Z | 1.7 | Week 12 build landed 36 min before Grok entry; no London game; early-week picks 3 of 5 (LA, CHI, BUF won; DAL, DEN lost); SEA@SF flipped to SEA 52.9% LOW; 13:14Z build preceded it
2026-12-03T23:20:42Z | Claude trigger (Thursday) | dispatched yes (gh api; GitHub MCP retired) | 2026-12-03T23:21:19Z | 1.3 | Week 13 build landed 31 min before Grok entry; KC@LA moved to a pick-em (-110/-110), pick LA at 50.0% MEDIUM
2026-12-06T13:30:40Z | Claude trigger (Sunday) | dispatched yes (gh api) | 2026-12-06T13:31:23Z | 1.7 | Week 13 build landed 37 min before Grok entry; no London game; Thursday LA pick lost (KC 17-10) at a 50.2% coin flip; 13:14Z Grok build preceded it; cron run 200 (Dec 4) failed, backstop only
2026-12-10T23:20:33Z | Claude trigger (Thursday) | dispatched yes (gh api) | 2026-12-10T23:21:12Z | 1.2 | Week 14 build landed 31 min before Grok entry; MIN pick at 69.1%; TB@BAL and BUF@GB graded MEDIUM, favorites held
2026-12-13T13:30:42Z | Claude trigger (Sunday) | dispatched yes (gh api) | 2026-12-13T13:31:29Z | 1.8 | Week 14 build landed 37 min before Grok entry; no London game; Thursday MIN pick won 10-9; TB@BAL still MEDIUM at 54.9%; 13:14Z Grok build preceded it
2026-12-17T23:20:29Z | Claude trigger (Thursday) | dispatched yes (gh api) | 2026-12-17T23:20:59Z | 1.0 | Week 15 build landed 31 min before Grok entry; SF pick at 81.8%; IND@TEN flipped to IND 51.0% LOW; BAL@PIT MEDIUM; 23:00Z Grok build preceded it
2026-12-19T20:50:35Z | Claude trigger (Sat, one-shot) | dispatched yes (gh api) | 2026-12-19T20:51:15Z | 1.3 | Week 15 Saturday build landed 69 min before SEA@PHI; SEA 84.0%, BUF 61.3%; TEN override intact; no Grok build or post since Block 21
2026-12-20T13:30:47Z | Claude trigger (Sunday) | dispatched yes (gh api) | 2026-12-20T13:31:34Z | 1.8 | Week 15 build landed 36 min before Grok entry; no London game; SEA and BUF picks won Saturday; TEN override intact at a 50.3% price; no Grok build or post since Block 21, BAL/CLE switch unconfirmed
2026-12-24T23:20:24Z | Claude trigger (Thursday) | dispatched yes (gh api) | 2026-12-24T23:21:23Z | 1.3 | Week 16 build landed 31 min before Grok entry; HOU pick at 72.0%; Christmas Day CHI/BUF/SEA and Saturday CIN/MIN on the card; no Grok post since Block 22
2026-12-25T16:50:37Z | Claude trigger (Fri, one-shot) | dispatched yes (gh api) | 2026-12-25T16:51:13Z | 1.3 | Christmas Day: Week 16 build landed 69 min before GB@CHI; Thursday HOU pick won 17-13; CHI 62.1%, BUF 61.4%, SEA 63.9%; no Grok build or post since Block 22
2026-12-26T20:20:33Z | Claude trigger (Sat, one-shot) | dispatched yes (gh api) | 2026-12-26T20:21:21Z | 1.3 | Week 16 Saturday build landed 69 min before CIN@IND; Thu/Fri picks 4 of 4 (HOU, CHI, BUF, SEA); CIN 79.4%, MIN 73.5%; no Grok build or post since Block 22
2026-12-27T13:30:39Z | Claude trigger (Sunday) | dispatched yes (gh api) | 2026-12-27T13:31:17Z | 1.6 | Week 16 build landed 37 min before Grok entry; no London game; early-week picks 5 of 6 (MIN lost to WAS 17-10); 13:13Z build preceded it (Grok buffer dispatch back); no Grok post since Block 22
2026-12-31T23:20:34Z | Claude trigger (Thursday) | dispatched yes (gh api) | 2026-12-31T23:21:15Z | 1.2 | Week 17 build landed 31 min before Grok entry; CIN pick at 82.5%; Saturday JAX 72.9% and KC 77.3% on the card; NO@ATL closest at 54.7%; no Grok post since Block 23
