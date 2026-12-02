# Research behind gemy-short-scripts

Research done in December 2026. Treat the structure rules as well-supported guidance and the exact numbers as provisional. Contents: 1) evidence for the structure, 2) what was not found, 3) facts bank for developer content, 4) idea bank, 5) sources.

## 1) Evidence for the structure

| Rule | Evidence | Confidence |
|---|---|---|
| Hook in the first 1-3 seconds | Repeated across vidIQ, CapCut, Entrepreneur and creator guides: weak hook and high swipe-away are the most common reasons a Short stalls. | Medium (mostly guidance, not controlled tests) |
| Hook 5 words or fewer | OverseerOS (Aug 2026, 1,178 million-view English Shorts hooks): median 11 words, middle half 9-13. Winner-only sample, extraction starts at 6 words, so it does not prove an optimum. One marketing source says simple curiosity hooks can be 3-5 words. A 5-word limit is stricter than the median but not contradicted, and it works only when visuals and on-screen text carry the context. | Low-medium |
| Hook delivered in 2-2.5 seconds | Opus blog (vendor): aim to finish the full hook in 2-2.5 seconds. | Low |
| No question needed | OverseerOS same-channel comparison: Shorts 10.8% questions vs long-form 10.6%. Niche study (long-form, English): AI/Technology hooks had a question mark only 6.8% of the time. | Medium |
| AI/Tech hook language | Niche study, 191 AI/Technology million-view long-form hooks: 30.4% use "you", 33.0% first-person, 16.8% contain a digit. Long-form, English, not Shorts. | Low-medium |
| Promise in seconds 3-5 | CapCut: hook 0-3, clear promise 3-5, then content, then short CTA. Entrepreneur: confirm the promise within the first five seconds, then deliver it. Guidance, not measured. | Low-medium |
| Promise must be specific | Opus: concrete promises with a number or time frame beat vague ones; if the value cannot be said in one sentence the hook is muddy. | Low-medium |
| Promise is not the answer | Loewenstein's information-gap theory of curiosity (well established): curiosity comes from a specific gap. Descript: the gap must close inside the video. One creator anecdote (low quality) says a headline that was also the payoff lost viewers at 3 seconds. | Theory high, anecdote low |
| Obstacle then solution for 30-60 s | Social Media Examiner (John Scott): simplify to obstacle then solution; do not end with "check the full video", the Short must stand alone. | Low-medium |
| Length 25-32 s | OverseerOS (Oct 2026, 16,537 short-form videos): 16-30 s had the highest pooled median views (36,970) vs 31-45 s (22,947), but within the same channels the advantage was small (57.4% of channels, 1.09x median ratio) and results flipped under other weightings. Opus: tutorial Shorts 25-40 s. Adobe survey (507 creators, March 2026): under 30 s favored for views, but subscriber growth split equally with 30-60 s. | Low-medium; test on the channel |
| Measure with Studio metrics | YouTube Studio: "Stayed to watch", engaged views, average view duration, average percentage viewed. | High |

## 2) What was not found

- No study isolating programming or coding Shorts for hook length, promise timing or video length.
- No Arabic-language data on Shorts hooks or retention.
- Hook and length studies describe videos that already succeeded, so they show patterns, not causes.
- Many hook "percent retention" claims online come from single creators; treat them as anecdotes.

The creator's own YouTube Studio data is the final judge. Suggest comparing two hook or length variants on similar ideas, about 5 videos each.

## 3) Facts bank for developer content (safe wording)

Always cite the source and date in the output. Never go beyond the wording limits.

**A. Anthropic skill-formation study (published Jan 29, 2026)**
- 52 mostly junior software engineers learned a new Python async library (Trio); some had an AI assistant, some coded by hand.
- Quiz right after the task: AI group about 50%, hand-coding group about 67% (a 17-point gap, roughly two letter grades). AI group was about 2 minutes faster, not statistically significant.
- How people used the AI mattered. Low scorers (below 40%) delegated code generation to the AI or relied on it for debugging. High scorers (65% or more) asked for explanations, asked conceptual questions, or asked for code and then asked why.
- Limits: new-library learning, small sample, comprehension measured immediately. The study is from Anthropic, the maker of Claude, so mention that when it helps credibility and suggest cross-checking.
- Safe Arabic: "في تجربة على ٥٢ مبرمج، اللي سلّم الشغل كله للـAI جاب أقل من ٤٠٪ في اختبار الفهم، واللي كان بيسأل ليه جاب ٦٥٪ أو أكتر."
- Do not say AI makes developers "forget", "dumber" or "slower". Do not generalize to experienced developers.

**B. Stack Overflow Developer Survey 2025 (published July 29, 2025)**
- 84% use or plan to use AI tools (76% in 2024). 46% say they do not trust the accuracy of AI output (31% in 2024). 75% would still ask a person when they do not trust the AI's answer.
- Safe Arabic: "٨٤٪ من المبرمجين بيستخدموا الـAI، و٤٦٪ مش واثقين في دقة اللي بيطلّعه."

**C. METR randomized trial (July 2025) and its 2026 update**
- 16 experienced open-source developers, 246 real tasks, tools available in early 2025. Developers expected to be 24% faster, were 19% slower, and afterwards still believed they had been 20% faster.
- In February 2026 METR said a follow-up could not be measured reliably because many developers would not work without AI, and that developers are likely more sped up now than in the 2025 estimate.
- Always attach "early 2025 tools" and mention the update when the number is used. The lasting lesson is the gap between how fast it feels and how fast it is, not the 19%.

**D. Token spending reports (TechCrunch, May 29, 2026, citing FT and The Information)**
- Amazon shut an internal leaderboard that ranked AI token usage after employees gamed it; Uber reportedly used its 2026 AI budget in the first four months. Use only with "حسب تقارير" and the outlet name; these are reports, not audited figures.

## 4) Idea bank (one payoff each)

1. After any AI code, ask "why does this work?" (fact A). Payoff: the question to ask.
2. Three questions to ask after AI code, the third being the key one (fact A). Payoff: the three questions.
3. Feeling fast is not being fast: measure your own work for a week (fact C with caveat). Payoff: a 3-step self-measurement.
4. Using AI more is not the same as getting more done (fact D). Payoff: one output-based metric to track instead.
5. Trust but verify: how to catch confident wrong answers fast (fact B). Payoff: a 3-step check.

## 5) Sources

- Anthropic, "How AI assistance impacts the formation of coding skills": https://www.anthropic.com/research/AI-assistance-coding-skills (paper: https://arxiv.org/abs/2601.20245)
- Stack Overflow, 2025 Developer Survey press release: https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/
- METR, July 2025 study: https://metr.org/blog/2025-07-10-early-2025-AI-experienced-os-dev-study ; Feb 2026 update: https://metr.org/blog/2026-02-24-uplift-update/
- TechCrunch, May 29, 2026: https://techcrunch.com/2026/05/29/coders-are-refusing-to-work-without-ai-and-that-could-come-back-to-bite-them/
- OverseerOS, Shorts hooks study (Aug 2026): https://www.overseeros.com/blog/youtube-shorts-hooks-study
- OverseerOS, hooks by niche (Oct 2026): https://www.overseeros.com/blog/youtube-hooks-by-niche-study
- OverseerOS, Shorts length (Oct 2026): https://www.overseeros.com/blog/best-youtube-shorts-length
- Adobe Express Shorts length survey (June 2026): https://www.adobe.com/express/learn/blog/youtube-shorts-length-study
- CapCut hook patterns: https://www.capcut.com/create/short-form-video-hooks-first-3-second-patterns
- Entrepreneur, hooks: https://www.entrepreneur.com/science-technology/how-these-smart-hook-strategies-can-improve-your-video/502929
- Opus, hook formulas: https://www.opus.pro/blog/youtube-shorts-hook-formulas ; Shorts length and format: https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention
- Descript, curiosity gap: https://www.descript.com/blog/article/the-youtubers-guide-to-the-curiosity-gap-how-to-keep-your-audiences-interest
- Social Media Examiner, Shorts and curiosity loops: https://www.socialmediaexaminer.com/youtube-shorts-hooks-and-curiosity-loops-that-explode-your-views/
