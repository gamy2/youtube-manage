---
name: gemy-youtube-short-maker
description: Produce a finished vertical YouTube Short from a supplied voiceover using synchronized word-by-word karaoke captions, spring-animated cards and original graphics. Use for voice-led Arabic or English Shorts and revisions to their colors, timing, or graphics.
---

# Gemy YouTube Short Maker

## Brief and timing

- Take the supplied voiceover as the timing master. Accept common audio formats such as WAV and MP3. If the user supplies a video for its voice, extract the audio while preserving the source. Measure the actual duration before planning.
- The original short format targets 31–37 seconds. Apply that range when the user requests the standard short format or its duration gate. If they explicitly waive the range or give a different duration, honor their latest direction. If the range is required and the take is outside it, give the measured duration and difference. Trimming silence is suitable only when allowed by the brief and verified against the speech. Keep the original recording intact and preserve the speech rate.
- Use the supplied text if it matches the take. With audio alone, transcribe it and build the storyboard from the recording. Derive one visual beat per idea and keep most beats around 3–5 seconds. Keep the hook short, show meaningful content from frame one, and derive the closing line or CTA from the take or brief.
- Use presenter footage where requested and supplied. A voice-only brief can use a full graphics composition. For mixed input, place any presenter window where it leaves room for captions. Preserve the supplied voice as the audio unless the brief requests additional sound.
- Use explicit colors before any visual default. For the established Gemy look, use `#22241E` for the background, `#FFC85A` for emphasis, `#404827` for ink on light cards, and warm cream such as `#F4ECD8` for the cards. Keep the Arabic font consistent within a project, using an open-license font with Arabic shaping such as Noto Sans Arabic.

## Captions and motion

1. Prefer local word alignment or timestamped transcription. Clean up obvious recognition errors in dialect and names, keep the spoken wording, and spot-check the opening, phrase boundaries, and final words. When only segment times exist, distribute words within each segment and adjust using audible pauses. Disclose material uncertainty.
2. Create a time map for beats, caption lines, and word starts. Keep sentences in natural short groups. Lay out each group on entry with upcoming words muted around 23% opacity. Reveal each word as spoken over about 0.12 s, leaving earlier words visible. Wipe a honey marker behind key words from the reading-start side. For Arabic use `dir="rtl"`, shape whole words, and isolate mixed Latin terms and numerals when needed.
3. Build at 1080 × 1920 and 30 fps by default. Keep key content inside x 64–1016 and y 160–1500. Above y 1000, the wider area can hold the main graphic. Below y 1000 keep text and essential art left of x 950 to clear UI controls. For diagram beats, place the caption card around y 1100–1450. Use at most three lines. Check text bounds on both sides, since RTL overflow may occur at the left edge.
4. Pair each idea with one main visual such as a floating card, rounded pill, isometric object, dotted connector, or progress graphic. Use these to clarify the narration. Give cards a short spring entrance, overlap scene handoffs briefly, and use subtle drift during holds. Avoid sudden flashes. Let the ending hold through the last words. Use heading-as-caption for headline beats to avoid duplicating text.
5. For a color-only or style-only revision, reuse the existing beat map, layout, and source voice. Export a separate revision if the prior file should remain available.

## Export and check

- Use a deterministic frame renderer such as a local HTML/CSS/SVG composition driven by a seekable timeline, or an equivalent tool. Advance by frame index at the target frame rate. Prefer local assets. Process chunks in parallel if the renderer supports it.
- Encode a playable vertical MP4 using H.264, yuv420p, AAC, and web playback metadata. Keep the audio in sync and the full speech audible. Check source-to-output duration within frame/encoder tolerance, confirm resolution and frame rate, and decode the finished file.
- Inspect several decoded frames spread through the finished video including the opening, the longest caption, a transition, and the ending. Check safe zones, readability, order of Arabic words, and alignment. Fix export or layout errors before delivery.
- Deliver the MP4 with duration, resolution, frame rate, and material choices such as estimated word timing. For a separately requested cover or publishing brief, coordinate with `gemy-short-thumbnail-maker` if available. Publication requires explicit authorization.
