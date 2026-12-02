---
name: gemy-shorts-title
description: Research a supplied YouTube Shorts script or ordered clip list and write a title, description, tags and two thumbnail text options. Use for Gemy's ranking Shorts packaging, including Arabic requests for عنوان ووصف وتاجز للشورت.
---

# Gemy Shorts Title

## Read the script, then research the topic

Start with the actual script, transcript or ordered clip list. If none is supplied, ask for it. Identify what viewers see, the subject, the ranking criterion (if any), the strongest supported moment and the intended audience. An Arabic production note can describe an English-language Short. Follow the requested publishing language, then the stated channel language, defaulting to English for this ranking channel.

Before drafting any copy, search using the subject and criterion from this script. For example, a countdown of goalkeepers saving penalties calls for searches about penalty saves and goalkeeper rankings. Reserve “fails” for clips that actually show failed attempts.

1. Use vidIQ YouTube search to find comparable Shorts in the target language. Check individual results for format and topic fit. Compare how recent and successful examples name the subject, express the ranking and tease a moment. Prefer direct comparables over unrelated high-view videos.
2. Inspect the closest examples with vidiq_get_videos_by_ids for actual titles, descriptions and available tags. Use vidiq_keyword_research on the best matching phrases to compare demand and competition where available. Choose wording that accurately describes the clips even when a broader phrase has higher volume. Treat view counts as context, never as proof that a tag caused views.
3. If vidIQ is unavailable, use public YouTube results or search the web for matching YouTube Shorts and inspect accessible titles and descriptions. Keep track of the examples actually checked. If live research fails entirely, tell the user and ask for comparable links or permission to draft from the script alone. Describe a script-only draft as such.

## When a deep competitor breakdown is requested

Use the requested channel, defaulting to UCnqtwXNVh-EzU8fYcxGhSnA for the creator's original benchmark. For routine packaging use this channel only when its videos match the topic. For a breakdown, follow this order:

1. Get subscribers, views and 30-day changes with vidiq_channel_stats. Compare equivalent periods when available before calling growth accelerating or plateauing.
2. Fetch popular videos with vidiq_channel_videos for long and short formats separately. Identify the topics and formats driving views in each.
3. Select 3–5 informative videos and inspect daily vidiq_video_stats. Compare daily gains over comparable ages and distinguish sustained interest from a single spike. Flag insufficient history.
4. Retrieve their descriptions and available tags with vidiq_get_videos_by_ids. Check prominent relevant phrases with vidiq_keyword_research.
5. Report trajectory, winning formats, keyword opportunities and a specific angle supported by the supplied script. Cite the examples behind conclusions. Keep this report outside the copy-ready fields.

## Return copy-ready packaging

Use the four labels below in order. By default deliver one title, a plain-text description block, a single comma-separated tags line and two short thumbnail options. Keep research notes or source links outside these fields.

**Title:** Write a specific, natural title. For a genuine ranking, “Ranking” plus the subject and criterion is a useful starting point. Include a count only when confirmed. Match emoji and tone to the footage.

**Description:** Put a clean version of the title on the first line, followed by a blank line and “Credits:” when clips require attribution. Use one line per clip in supplied order, formatted as `@handle (1)`. Preserve supplied handles exactly. Use `[handle needed] (2)` for an unidentified creator at a known position. When the number or order is unclear, ask for the missing mapping outside the description and avoid guessing numbered entries. For wholly original footage, omit the credits block unless requested.

**Tags:** Choose a compact set covering the exact topic, specific action and relevant format. Use phrases found in research when supported by the script. Drop generic filler and near-duplicates.

**Thumbnail text:** Give two quoted alternatives for the creator to choose from. Keep each readable at a glance, usually 2–5 words. Anchor one in a visible moment and the other in the reaction or stakes. Check that both pay off in the footage.
