---
name: gemy-youtube-post-maker
description: Create Arabic YouTube Community image posts (بوست يوتيوب) for a video or idea. Use for typographic or illustrated carousels, stacked before/after comparisons, and video recaps with square PNGs, an Arabic caption, and a closing subscribe and salawat slide.
---

# Gemy YouTube Post Maker

Turn a video or idea into a mobile-readable Arabic YouTube Community post. Deliver 2–5 content images, one closing image, and a caption. Default to four content images, a typographic layout, and simple Arabic with a light Egyptian flavor.

## Gather the brief

Use the title or topic, the key points or script, and the channel name when it will appear on the closing slide. If an essential detail is missing after reviewing supplied material, ask for the missing details together. Include a video link in the caption when supplied. Base every claim about the video on the supplied material.

Use the comparison layout for repeated illustrated comparisons or references with two stacked scenes. Keep the structure and label positions consistent. When the user names different example domains, give each domain its own slide with a complete start-to-result pair. Treat new examples as illustrations of the idea and attribute only the supplied material to the video.

## Build the post

1. Open [the Arabic copy guide](references/arabic-copy.md) and [the design system](references/design-system.md). Plan a hook, one idea per following image, and a payoff or reason to watch the full video. Write short lines. Mark one highlight per typographic content image with `*...*`.
2. Create `yt-posts/<short-slug>/` in the task workspace or use the user's chosen output location. Write `spec.json` and use [the example spec](assets/example-spec.json) as a model. If the user wants illustrations, follow [the illustration guide](references/illustration-prompts.md) and place artwork in `art/` beside the spec. Keep all Arabic text in the render spec.
3. Run the renderer and validator using paths relative to this skill folder. Prefer the Python in the skill's `.venv` when present. Otherwise use an available Python, including the Codex workspace runtime where available, and install [the Python dependencies](requirements.txt) if imports are missing. The renderer loads the bundled fonts relative to its own location.

   ```sh
   python "<skill-folder>/scripts/render_post.py" "<post-folder>/spec.json"
   python "<skill-folder>/scripts/validate_post.py" "<post-folder>/out"
   ```

4. Inspect `out/_preview.png` at phone size and inspect every numbered PNG. Check Arabic shaping, line breaks, margins, emphasis, and closing-slide order. Fix and re-render before delivery if anything fails.
5. Save the caption in UTF-8 as `caption.txt`. Review the caption and slides against [the YouTube checklist](references/youtube-rules.md).
6. Report in Arabic. Link the numbered PNGs in upload order and give the caption and brief upload steps. Mention defaults that affected the result.

## Layout and copy rules

- Render all slides at 1080 × 1080 with 90 px safe margins. Use charcoal `#22241E`, honey `#FFC85A`, olive `#404827`, and cream `#F4EDD8`. Use honey text on charcoal and honey markers behind olive text on cream. Keep the typography and card radius consistent, with Western digits for numbering.
- The renderer appends a text-only slide with salawat and `اشترك في القناة`. Include the channel field when its name should appear. Keep sacred figures out of illustrations. Keep religious wording separate from jokes and memes.
- Keep illustrations free of text, logos, branded interfaces, and copyrighted characters. Avoid fabricated metrics, results, and guarantees.
- Keep the post specific to the video or idea. Use at most three hashtags. Avoid fabricated urgency, engagement exchanges, and rewards for subscribing.
