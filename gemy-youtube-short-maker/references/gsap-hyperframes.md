# Rendering a voice-led Short with GSAP or HyperFrames

## Place motion on the voiceover clock

Use seconds from the start of the final audio mix for beat and word timestamps. In GSAP, give each beat a label at its measured onset. Add artwork tweens at that label and caption tweens at individual word times. A scene timeline nested at a beat label uses scene-local times, so subtract the scene start once. A timeline attached to the root uses the original timestamps. [GreenSock GSAP skills](https://github.com/greensock/gsap-skills/tree/main) · [Timeline positions and nesting](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-timeline/SKILL.md)

For example, if the second scene begins at 3.20 s and the narrator names a command at 3.64 s, place the command reveal at 0.44 s inside that scene. Move the recognizable graphic across the cut on a shared parent layer that stays visible throughout the handoff. Put the honey pulse on an inner word span so its scale can change without moving the line. Set the marker's transform origin to the right for Arabic and to the left for English.

Build the visual state from explicit initial styles and timeline tweens. Reserve the word's full width before it appears. Keep audio cues in the mix or on timed media tracks. A callback that plays a sound or inserts a caption can be skipped when rendering begins mid-scene.

## Render with HyperFrames

Use this route when the project uses HyperFrames or its local renderer is available. For an existing frame renderer, the same timing map and seek check apply. [HyperFrames repository and quick start](https://github.com/heygen-com/hyperframes) · [HyperFrames authoring skill](https://github.com/heygen-com/hyperframes/tree/main/skills/hyperframes)

1. In the HTML entry point, give the root a stable `data-composition-id`, `data-start="0"`, the measured duration in seconds, and the Short's `data-width="1080"` and `data-height="1920"`. Declare timed clips with `data-start`, `data-duration`, and `data-track-index`. For simultaneous voice and effects, assign separate audio tracks. If the project uses a finished mix, include it once and mute any duplicate presenter audio.
2. Build a paused GSAP master timeline. Register it under the root's exact composition ID, for example `window.__timelines ??= {}; window.__timelines.short = master;` for `data-composition-id="short"`. Keep fonts, illustrations, and audio available to the render process. Load the Arabic font before measuring caption bounds.
3. Run the project's HyperFrames CLI from its composition directory. Use `hyperframes lint` to check markup, `hyperframes preview` to scrub, and `hyperframes render` to export. Use the installed CLI's render help to select the requested frame rate and output path.
4. Before a full render, seek directly to the first highlighted word after a cut. Note the visible word, marker width, and graphic position. Seek back to frame zero and advance to the same frame. Both paths should show the same state. If they differ, inspect callback-driven changes, wall-clock timers, and delayed font loading. Then run the skill's normal MP4 and audio checks on the encoded file.
