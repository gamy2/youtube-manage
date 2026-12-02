---
name: gemy-short-scripts
description: Writes, rewrites and checks YouTube Shorts scripts (25-32 seconds, Egyptian Arabic by default) for a channel about programming, self-development and productivity for developers in the AI era. Enforces a research-based structure - hook of 5 words or fewer in seconds 0-3, a specific promise in seconds 3-5, a body, and a payoff that delivers exactly what the promise said - with word budgets calculated from the speaking rate and a visual plan for every beat. Use this skill whenever the user asks for a short script, a شورت, سكريبت, هوك or وعد, a short-video idea for developers, a rewrite or review of a script, or a word-count and timing check for a Short, even if they never say "skill" or name the channel.
---

# gemy-short-scripts

Write Shorts scripts that earn every second of a developer's attention. The structure below comes from research (see `references/research.md`), and the numbers are the creator's own working values.

## Parameters (provisional - update here when the creator confirms or changes them)

| Parameter | Value |
|---|---|
| Speaking rate | 2.5 words per second |
| Video length | 25-32 seconds, silences already cut |
| Hook | seconds 0-3, 5 words or fewer |
| Promise | seconds 3-5, 4-6 words |
| Language | natural Egyptian Arabic, English tech terms stay English |

If the creator changes a number, change it in this table and in the constants at the top of `scripts/check_script.py`, then use the new value everywhere.

## Word budget at 2.5 words/second

The hook is delivered slowly with emphasis across 0-3s, so the first 5 seconds hold about 10 words. Everything after that runs at the speaking rate.

| Length | Total words | Hook | Promise | Body | Payoff + close |
|---|---|---|---|---|---|
| 25 s | ~60 | <=5 | 4-6 | ~35 | ~15 |
| 28 s | ~68 | <=5 | 4-6 | ~43 | ~15 |
| 32 s | ~78 | <=5 | 4-6 | ~53 | ~15 |

Run `python scripts/check_script.py --budget` to print this table for the current parameters.

## Why the structure looks like this

- Viewers decide in the first 1-3 seconds, so the hook carries one concrete subject plus tension and nothing else. The visual and the on-screen text carry the context, which is why 5 words are enough.
- The promise tells the viewer what they will be able to do or know by the end. It must be specific enough to say in one sentence, and it must not be the answer, because a promise that is already answered gives the viewer no reason to stay.
- The payoff delivers exactly the thing the promise named. A promise the video does not keep burns trust and hurts retention later.
- The first visual has a job: it shows the viewer's problem or the result, so the idea lands within two seconds even with the sound off. The ending shows the promised result before any ask.
- One idea per Short. If the idea needs two payoffs, it is two Shorts.

## Workflow

1. **Fix the idea.** Write the single takeaway (the payoff) in one sentence. If the user gave only a topic, derive it. If the user gave nothing, propose 3 ideas from `references/research.md` (facts bank) and let them pick.
2. **Choose the forms.** Pick one hook pattern and one promise form from `references/patterns.md`. Match them: a contradiction hook pairs with a "unless you do X" promise, a number hook pairs with an open-loop promise, and so on.
3. **Plan the visuals.** Read `references/visuals.md`. Name the viewer, their problem and the payoff, then decide what the first frame shows so the idea is clear in two seconds even on mute. Give each beat one purpose and show the exact tool, command or setting when it is mentioned, reusing the same example across beats.
4. **Draft** HOOK (<=5 words), PROMISE (4-6 words), BODY (2-3 beats, one point each, concrete before abstract), PAYOFF (delivers the promise, then one closing line that opens a small loop or asks one specific question for the comments).
5. **Check the numbers.** Save the draft in the tagged format below and run `python scripts/check_script.py draft.txt`. Fix every flag before showing it.
6. **Check the claims.** Every statistic needs a source and a date. Use the facts bank in `references/research.md` with its wording limits. If a fact is not there, search the web first and cite what you found. Never state the METR "19% slower" figure without saying it measured early-2025 tools.
7. **Deliver** in the output format below.

Tagged draft format for the checker (one segment per line, several BODY lines allowed; a full sample is in `assets/example-draft.txt`):

```
HOOK: ...
PROMISE: ...
BODY: ...
PAYOFF: ...
```

## Voice rules

- Write in Egyptian colloquial (العامية المصرية), not Modern Standard Arabic, for the spoken text, the on-screen text and the replies to the creator. Write it the way a developer from Egypt talks to a friend: short spoken sentences, no formal or AI-sounding phrases (avoid "في عالم اليوم", "دعونا نتعرف", "في هذا الفيديو سنتحدث").
- Replace written-Arabic words with the spoken ones. Re-read the draft once and fix every one that slipped through:

| Written (avoid) | Spoken (use) |
|---|---|
| لماذا / ماذا / كيف | ليه / إيه / إزاي |
| هذا / هذه | ده / دي |
| الآن / اليوم | دلوقتي / النهارده |
| لكن / فقط | بس |
| يجب / أريد / سوف | لازم / عايز / هـ + الفعل (هتعمل) |
| لا يوجد / كثير | مفيش / كتير |
| لأن / الذي | عشان / اللي |
| شيء / أفضل / أيضاً | حاجة / أحسن / كمان |
| يستطيع / يمكنك | يقدر / تقدر |

- No greeting, no channel intro, no "قبل ما نبدأ". The first word is the hook.
- Keep English terms as developers say them: AI, prompt, API, debug, code.
- Count words the way the checker does: "الـAI" is one word, a number like "٥٢" is one word.
- Do not make the hook and the answer the same sentence. Do not end with "شوف الفيديو الكامل"; the Short must be complete on its own.
- Hooks and promises are claims the video must keep. Do not write a personal claim ("I did X") unless the creator confirms it is true.

## Output format

Always return, in this order:

1. A timed table: time | words | spoken text | on-screen text (3-5 words) | visual. The visual column follows `references/visuals.md`: the first frame shows the problem or result, each beat names the exact tool or command shown, and the payoff is held on screen before any call to action.
2. The checker result: words per segment, estimated total seconds, and any flags (or "all checks passed").
3. Two alternative hooks with their matching promises, for testing which one holds viewers.
4. Sources for every claim in one line each, with dates.
5. The four-question phone-size review from `references/visuals.md`.
6. One line reminding that the numbers are provisional, and what to compare in YouTube Studio after publishing: "Stayed to watch", engaged views, and average percentage viewed.

## After publishing (when the creator shares results)

If the creator reports retention results, help them compare hook variants and lengths on the same kind of idea, and suggest updating the parameters table. A cliff in the first seconds means the hook or promise missed; a drop in the middle means the body is too long or too abstract; a drop right before the end means the payoff is slow.
