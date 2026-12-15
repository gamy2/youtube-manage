# YouTube audience and chapters

## Before publication

Watch the first 30 seconds against the actual title and thumbnail. Identify the first concrete value, a possible expectation mismatch and the time of the first real explanation. If packaging is absent, label the inferred promise. Check that each section advances a question, the viewer can follow the proof, and a CTA leaves the resolution visible. Mark these as editorial observations. A predicted retention percentage has no evidentiary basis.

For a requested package, pair a specific, supported title with a complementary thumbnail concept. Do not invent viewer results. Leave room for an end screen only if useful and eligible, within the last 5–20 seconds of a video of at least 25 seconds. Do not add filler to reach an eligibility threshold.

Write chapter names around distinct outcomes or actions in the creator's language. Rebuild starts after final assembly. Start at 00:00, include at least three ascending timestamps and allow at least ten seconds per chapter including the last. Merge short sections where natural. Omit chapters if this would force fake structure. Distinguish valid chapter formatting from channel feature eligibility.

## After publication, when requested

Use supplied Studio evidence or an authorized connector. When available, the vidIQ retention-analysis skill can guide reads for an identified channel, video, dates and long-form format. Check availability and any costs first. Without private data, provide a content review only. Keep any access within the user's request.

1. Confirm published duration, version and context. Note date range, views, traffic mix and available audience segments. Compare similar lengths and topics at similar ages. Studio highlights can take time or be absent. Review average view duration alongside percentage viewed when available. Use thumbnail impressions and CTR for packaging context, and distinguish them from post-click viewing.
2. For an API-style single-video CSV with columns elapsedVideoTimeRatio,audienceWatchRatio expressed as ratios, run the following against the actual final edit. This command does not fetch data or parse generic Studio screenshots.
~~~powershell
& $py "$s/retention.py" work/edit.json analytics.csv work/intervals.json
~~~
3. Each end ratio k/100 maps to [(k−1) × duration / 100, k × duration / 100). At 20 minutes each interval covers 12 seconds. Use the Studio Intro metric for a measured 30-second reading. Never interpolate missing bins as observations. A watch ratio above 1 can reflect replays. Relative retention performance is comparative, not a share of viewers. Differences between ratios × 100 are percentage points.
4. Inspect surrounding bins, previous and overlapping shots, spoken content, audio changes and alternate traffic explanations. A spike can mean interest or confusion. A decline can include skipping or leaving. Report time range, observed values and source, likely interpretations, confidence and one specific test for a comparable upload. Sparse evidence warrants lower confidence. Avoid universal thresholds or causal claims based on a single graph.

Example only — between adjacent bins an example watch ratio moves from 0.72 to 0.64. Report a decline of 8 percentage points. If the interval covers both a repeated setup and a dense table, inspect both. Test one earlier table reveal while keeping the spoken setup. Compare with similar videos and source mix. Do not attribute the drop to one frame.

## Select what to review

retention.py keeps every observed bin and adds triage, a local review aid. It examines six consecutive nonempty bins, three on each side. The level after the boundary must be entirely lower and the smallest separation between the two groups must exceed all four within-side steps. It estimates ordinary movement with the median absolute step, subtracts it from the boundary change and three times it from the difference of side medians, then ranks by the smaller positive remainder. Treat the score as an editorial ordering heuristic. Report the actual change separately. Compare eligible_windows to 95 possible windows. Missing rows, nonsustained spikes, gentle slopes and early or late changes can be absent from the queue. Still inspect the intro, ending, spikes and important proofs manually. Do not infer cause from the ranking.

## Channel and series decisions

For requested packaging, pair each angle with a concrete title, a distinct thumbnail focal point, a first-30-second expectation and a timestamped proof in the final cut. Remove unsupported numbers from both title and image. If an approved promise lacks proof, state what shot is missing and give a supported alternative. For a [YouTube experiment](https://support.google.com/youtube/answer/16391400?hl=ar), check eligibility and offer two or three materially different choices. Keep one variable fixed for an isolated test. Interpret a joint change as a package. Put the strongest defensible option first. Use Studio's watch-time verdict, allowing an inconclusive result. Never launch a test without authorization.

Make the current episode understandable to a new viewer. State any prerequisite briefly, resolve today's question, then point to one verified next video with a timed end-screen position. When none exists, record a future topic privately. Do not imply an available link. [Official series playlists](https://support.google.com/youtube/answer/6084043?hl=ar) are a separate channel action. If data is supplied, compare similar uploads at equivalent age and traffic mix in [Advanced Mode](https://support.google.com/youtube/answer/9717005?hl=ar). Record one decision for next time and the metric that would challenge it.

## Returning viewers

A watch ratio of 1.20 can reflect replays of one interval. It gives no count of returning viewers. Read [Audience reports](https://support.google.com/youtube/answer/9314416?hl=ar) only when authorized and available. Compare equivalent non-overlapping periods and account for changes in the mix of long videos, live streams and Shorts. Distinguish returning viewers from [new, casual and regular viewers](https://support.google.com/youtube/answer/10246996?hl=ar). For a requested series experiment, answer a recurring question in a standalone follow-up, record other uploads during the window and check for a trend without attributing channel-wide change to a single episode.
