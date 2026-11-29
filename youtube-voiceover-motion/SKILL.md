---
name: youtube-voiceover-motion
description: Produce a full-length narrated YouTube video from supplied audio or the audio track of a video. Use for voiceover-led production requests where the entire picture is original animation, transitions and graphics, with zero source footage.
---

# Full-length voiceover motion graphics

## Identify the channel first

For every workflow, start by asking for the YouTube channel name and link in the user's language (for example, «اسم قناتك على يوتيوب إيه، وإيه رابطها؟»). Reuse details already supplied for this channel and ask only for missing details. If the user switches channels, establish the new channel's identity and branding. Use the confirmed name for channel credits and the supplied link for channel-specific research. If the channel has no link yet, continue with the name and supplied material. Match the requested language, or the source language and audience when unspecified.

Deliver a playable MP4 covering the complete narration. Let the recorded voice determine the running time. Default to 1920 × 1080, 16:9, 30 fps for the channel, and follow a requested format when supplied. Use the supplied recorded voice and requested language. For Arabic content, use natural Arabic on screen and keep technical tokens in their original spelling.

## Ask about branding before editing

After identifying the channel for a video brief, use colors and logo already supplied or approved for this project. Ask once in the user's language for missing choices before designing scenes. Example in Arabic: “إيه ألوان الهوية اللي تحب نستخدمها؟ وعندك لوجو تحب يظهر في الفيديو؟ تقدر تبعت أسماء الألوان أو أكوادها، وترفق اللوجو أو تبعت مساره.” Ask only for what is missing. Accept defaults, no logo, or a partial answer and proceed.

Apply the supplied colors to the rendered backgrounds, text, captions, diagrams and accents. With one brand color, use it for emphasis and choose readable neutral surfaces and text. If the creator gives no colors, use off-white (#F8F5ED), black (#000000) and gold (#D4AF37). Place the supplied logo in the video, for example on the opening or end card, preserving its colors, proportions and transparency. With no logo, omit the mark. Check the palette and any supplied logo in an exported frame.

## Set up the narration master

Identify the narration track, checking language and speaker when the container has multiple tracks. An audio recording and a narrated video follow the same workflow. With a video input, extract just the selected audio to a working file. An audio file with embedded album art needs the same explicit stream selection. For example, when the first audio track is the intended narration, run:

```sh
ffmpeg -i "input.mp4" -map 0:a:0 -vn -sn -dn -c:a pcm_s24le -ar 48000 "work/narration.wav"
```

Keep the source outside the visual project. The picture track must contain zero source frames, including thumbnails, stills, cutouts, blurred backgrounds, traced frames and picture-in-picture. Build the picture from newly authored shapes, illustrations, typography and diagrams. If the input lacks usable speech, ask for the intended voice track.

Review the full recording and map each idea with times from the audio. Use a supplied transcript, a locally available transcription tool, or manual listening. Check names, numbers, commands, and language switches against the recording. Preserve substantive content, order, qualifications and the ending. Keep meaningful pauses. If a tighter edit is requested, finish the audio edit first and retime graphics to that master. Keep audio continuous across scene renders.

## Turn spoken ideas into scenes

Group the narration into sections by changes in the idea being taught. In the working storyboard, record each scene's in/out, exact spoken cue, what the viewer should understand, visual layers, motion, and exit into the next scene. Cover the complete master, including its final phrase. When a phrase such as «اضغط هنا» depends on missing visual context, use the named action if identifiable. If the target is essential and ambiguous, flag that specific cue for clarification.

Use the confirmed palette for canvas, text and emphasis. Compose in the target language's reading order. Keep code, paths and commands on separate left-to-right layers when needed. Select a visual that actually conveys the spoken relationship:

| Narration | Original visual and movement |
| --- | --- |
| A process or hierarchy | Draw nodes in explanation order. Extend a connector from the active node, reveal its destination on the corresponding word, then hold the full relationship. |
| A software action | Construct a simplified editor, terminal or control from shapes and text. Animate the actual narrated command or interaction. Label a conceptual mockup when it could be mistaken for evidence of a real run. |
| A comparison or measured change | Hold the frame or axes steady and animate only the changing quantity. Use traceable values, comparable units, and a readable final state. Use a qualitative diagram for a qualitative claim. |
| A story or abstract idea | Give a person, object or concept a consistent illustrated shape. Change its position or relationship when the narration introduces a consequence. Reuse it to connect later scenes. |

For example, on «هنفتح المجلد» a folder can unfold into a workspace. Keep its outline fixed while the icon becomes the window frame. Type the spoken folder name on the next cue. Hold the complete path long enough to read. This works from voice alone.

## Animate, render and review

Give each explanatory element an entrance, a resting pose, and a reason to move again. Use easing, staggered reveals, drawn lines or a shared object across a scene change. Keep long explanations varied by developing the diagram or switching visual scale when the idea changes. Protect reading time around code and numbers. Place the narration on one timeline beneath the entire picture.

Use an available renderer that supports the required writing system and keyframed or frame-by-frame animation. For long projects, render scenes with matching dimensions, frame rate and pixel format. Define scene boundaries as start-inclusive and end-exclusive on the master frame grid. Set the end of the picture to the first frame boundary at or after the end of the narration. Check joins for missing or duplicated frames, then assemble a silent graphics track. Export to a new MP4. Example when the picture is already encoded as compatible H.264:

```sh
ffmpeg -i "work/graphics.mp4" -i "work/narration.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart "voiceover-motion.mp4"
```

Before delivery, check the visual asset list and render inputs for zero source imagery. Verify the exported audio and video streams, dimensions, and duration against the master. Investigate any discrepancy beyond frame rounding or audio codec padding. Sample playback at the opening, section joins, a technical or mixed-language cue, and the final sentence. Review motion across successive frames, text shaping, mobile readability, speech clarity and cue alignment. Deliver the MP4 with its duration and disclose any material review limit.
