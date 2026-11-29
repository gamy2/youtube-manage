---
name: youtube-shorts-motion
description: Analyze source video or audio from any genre and edit one 31–37 second vertical YouTube Short led by the original audio, with branded motion graphics and at most 10 seconds of source imagery in total.
---

# Audio-led animated Shorts

## Identify the channel first

For every workflow, start by asking for the YouTube channel name and link in the user's language (for example, «اسم قناتك على يوتيوب إيه، وإيه رابطها؟»). Reuse details already supplied for this channel and ask only for missing details. If the user switches channels, establish the new channel's identity and branding. Use the confirmed name for channel credits and the supplied link for channel-specific research. If the channel has no link yet, continue with the name and supplied material. Match the requested language, or the source language and audience when unspecified.

Deliver a playable vertical MP4 for a production request. Default to 1080 × 1920, 30 fps, one Short, and about 34 seconds. Match the requested language. Keep the speaker's phrasing and preserve English names, commands, and code. Open linked content only when accessible. If playback or source audio is unavailable, request the recording or audio file; a transcript can support a proposed edit but cannot supply the original voice.

## Ask about branding before editing

After identifying the channel for a video brief, use colors and logo already supplied or approved for this project. Ask once in the user's language for missing choices before designing scenes. Example in Arabic: “إيه ألوان الهوية اللي تحب نستخدمها؟ وعندك لوجو تحب يظهر في الفيديو؟ تقدر تبعت أسماء الألوان أو أكوادها، وترفق اللوجو أو تبعت مساره.” Ask only for what is missing. Accept defaults, no logo, or a partial answer and proceed.

Apply the supplied colors to the rendered backgrounds, text, captions, diagrams and accents. With one brand color, use it for emphasis and choose readable neutral surfaces and text. If the creator gives no colors, use off-white (#F8F5ED), black (#000000) and gold (#D4AF37). Place the supplied logo in the video, for example on the opening or end card, preserving its colors, proportions and transparency. With no logo, omit the mark. Check the palette and any supplied logo in an exported frame.

## Find the short inside the recording

Listen or use a timed transcript and check it against the recording. Look across the material for a question with a concrete answer, a surprising comparison, a revealing anecdote, or a problem whose solution can be demonstrated. Compare candidates by standalone clarity, strength of the recorded delivery, and whether the payoff fits within the duration. Select one. Retain any qualification needed for the claim to remain accurate. A strong passage may come from the middle of the source.

Cut the original audio first. Choose a line that makes sense to a new viewer immediately, keep the minimum context, and land on a complete thought or audible result. Join nonadjacent excerpts at natural phrase boundaries and check the resulting meaning. Record source in/out for each excerpt. If a passage runs long, choose tighter wording actually present in the source or a different passage. For a music, performance, or ambient clip, build around an audible phrase or change. If the material is silent, ask for the intended audio or permission to create narration.

## Design the picture around the audio

Storyboard on the output timeline. For each spoken or audible cue, note the new visual information, entrance, hold, exit, and whether source imagery is visible. Use the confirmed palette for canvas, text and emphasis. Design directly for portrait. Keep text readable around player controls and put LTR tokens in separate layers when necessary.

- Give each beat an original graphic that explains it. A sequence can use cutout objects moving between cards, a comparison can share one fixed axis, and a process can use a line drawing itself toward the next step. Use data-backed numbers for charts. Animate a specific word, relationship, or result on its sound cue.
- Favor motion throughout. Stagger entrances, use easing, connect adjacent scenes with a shared object or match cut, and leave reading holds after the movement settles. For a tutorial, for example, animate a command being typed, use its blinking cursor as the transition to a result card, then highlight the result on the spoken payoff.
- Reserve original pictures for moments where seeing the real thing matters. Count every output frame containing source video, stills, cropped or masked excerpts, picture-in-picture, freeze frames, and visible fades against **one combined 10-second budget**. Simultaneous layers count once. Repeated appearances at different output times count again. Original audio may continue throughout. Zero seconds of source picture is valid.
- Keep the remainder original motion design on the selected canvas. With a 34-second cut and 7 seconds of visible footage, design the remaining 27 seconds as graphics. Place real footage in a portrait-safe crop or inset when detail would otherwise be lost.

## Render and verify

Keep a working frame ledger at 30 fps with all source-picture intervals on the final timeline. Boundaries are start-inclusive and end-exclusive. Include transition handles showing even a partially visible source image. Example working JSON for a 34-second edit:

```json
{"total_frames":1020,"source_picture":[[90,180],[720,840]]}
```

Run `python scripts/check_timing.py ledger.json` from the skill folder. This example uses 210 source frames (7 seconds). The script checks the plan. After export, inspect the actual MP4 with the available decoder for 9:16 framing, an audio stream, and duration in the inclusive 31–37 second window, including audio tails. Compare the actual frame count and visible transition boundaries with the ledger. Correct and re-export any overrun.

Listen across speech edits and watch the opening, transitions, and payoff at phone size. Check that animation lands on the intended sound cue and identifiable source imagery ends within budget. Deliver the MP4 and report actual duration, cumulative source-picture time, and a short explanation of the chosen moment. State any material verification limit.
