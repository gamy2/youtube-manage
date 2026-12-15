# Research notes and tool choices

Choose the smallest set that serves this project. The external projects below are references or optional integrations. No extra agents, accounts, subscriptions or automatic installations are required.

## Local skill decisions

- **gemy-youtube-short-maker** contributes the master voice clock, Gemy palette, mixed-script handling, cue attack compensation, seek tests and encoded-file review. Replace the vertical safe zones, compulsory early SFX, recurring pulses and rapid beat rules with readable horizontal compositions paced by comprehension.
- **youtube-editing** informed source logging and tutorial comparisons. **youtube-voiceover-motion** is an option for an all-graphics chapter. Retain the creator's original photos and footage for a mixed production. Do not inherit extra approval gates or a conflicting identity.
- **youtube-editor** and its youtube-agent module informed script, edit-list and packaging handoffs. The [upstream YouTube Agent](https://github.com/Jakeschincariol/youtube-agent-skill) separates these jobs. Use evidence over formula scores. **vidiq-retention-analysis** is optional for an authorized channel review. The provided local CSV script works independently.

## Technical references

| Need | Reference and decision |
| --- | --- |
| Local transcription | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) accepts a local model. The example [multilingual base Q5_1 model](https://huggingface.co/ggerganov/whisper.cpp/blob/main/ggml-base-q5_1.bin) is 59,707,625 bytes with SHA-256 422f1ae452ade6f30a004d7e5c6a43195e4433bc370bf23fac9cc591f01a8898. Treat its output as a draft, especially with Egyptian Arabic and code-switching. |
| Higher-throughput speech or tight word cues | Consider [faster-whisper](https://github.com/SYSTRAN/faster-whisper) with local weights or [WhisperX](https://github.com/m-bain/whisperX) for forced alignment. Confirm that the installed language model handles the actual dialect and vocabulary. Skip word-level alignment for simple phrase captions. |
| Inspection and assembly | [FFmpeg command options](https://ffmpeg.org/ffmpeg.html), [filter reference](https://ffmpeg.org/ffmpeg-filters.html) and [ffprobe](https://ffmpeg.org/ffprobe.html) cover stream selection, timestamps, scaling, compositing, loudness and decoding. The bundled path works with FFmpeg alone plus Python. [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) can shortlist cuts in long source reels. Confirm semantic boundaries manually. |
| Layered graphics | Use [Remotion Agent Skills](https://www.remotion.dev/docs/agents/skills) for an existing React timeline. Use [HyperFrames](https://github.com/heygen-com/hyperframes) with [GSAP skills](https://github.com/greensock/gsap-skills) for an HTML composition with explicit seekable timing. Check the selected renderer’s license before use. Choose one for an insert and retain its source. |
| Editing interchange and typography | [OpenTimelineIO](https://opentimelineio.readthedocs.io/en/latest/) can carry editorial cut information when adapters are available. Preserve media and composite files separately. [W3C bidirectional text guidance](https://www.w3.org/International/articles/inline-bidi-markup/) informs mixed RTL and LTR labels. |

## YouTube primary guidance

- [Editing and shot planning](https://support.google.com/youtube/answer/11221953?hl=ar) informs the distinction between A-roll, contextual shots and a readable pace.
- [Audience retention](https://support.google.com/youtube/answer/9314415?hl=ar), [time dimensions](https://developers.google.com/youtube/analytics/dimensions#elapsedVideoTimeRatio) and [metric definitions](https://developers.google.com/youtube/analytics/metrics#audienceWatchRatio) guide pre-publication checks and evidence-based post-publication review.
- [Video chapters](https://support.google.com/youtube/answer/9884579?hl=ar), [caption formats](https://support.google.com/youtube/answer/2734698?hl=ar) and [end screens](https://support.google.com/youtube/answer/6388789?hl=ar) guide timed text and final layout.
- [Upload encoding](https://support.google.com/youtube/answer/1722171?hl=ar) supports progressive H.264, 4:2:0, fast-start MP4, AAC-LC at 48 kHz and source-rate delivery.
- [YouTube Audio Library](https://support.google.com/youtube/answer/3376882?hl=ar) explains track-specific attribution. Check [altered or synthetic content disclosure](https://support.google.com/youtube/answer/14328491?hl=ar) for realistic alterations. Verify current rules and availability when actually preparing a publication.

## Studio 2 research

- [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) support drawbox timeline expressions, sidechaincompress, amix and ebur128. [OpenTimelineIO time ranges](https://opentimelineio.readthedocs.io/en/latest/tutorials/time-ranges.html) clarify source versus sequence positions. Local implementation uses FFmpeg and Python. No third-party code or weights are bundled.
- [PyDub](https://github.com/jiaaro/pydub) and [Pedalboard](https://github.com/spotify/pedalboard) are optional for more elaborate audio work. Check package and plug-in licenses. [AudioCraft](https://github.com/facebookresearch/audiocraft) model weights carry separate noncommercial conditions. Avoid these weights for monetized deliverables without suitable rights.
- For custom inserts consider [PixiJS masks](https://github.com/pixijs/pixijs), [OpenCV tracking](https://github.com/opencv/opencv), [MediaPipe segmentation](https://github.com/google-ai-edge/mediapipe) or [Motion Canvas](https://github.com/motion-canvas/motion-canvas). Confirm individual model terms and recheck cut boundaries, hands, hair and occlusion. A still reference cannot guarantee tracking through a scroll.

## Further production options

- For future camera recording, [OBS Studio](https://github.com/obsproject/obs-studio) can capture screen and sound. Keep a separate clean camera and a common clap. Run a short playback check of the actual recorded tracks before the long take. [LosslessCut](https://github.com/mifi/lossless-cut) can extract large source ranges. Confirm cut accuracy at keyframes and leave handles.
- [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) can review SRT line breaks and sync in a dedicated editor. Keep private recordings away from optional cloud services. [libass](https://github.com/libass/libass) supports an independent styled preview when compiled with shaping and bidirectional support. Verify actual font fallback and YouTube's separate subtitle behavior.
- Optional noise-reduction decisions appear in [the sound guide](effects.md). [libebur128](https://github.com/jiixyj/libebur128) offers an independent meter when needed. Measure final packet tails as well as average levels. External tools are not part of this skill archive.
