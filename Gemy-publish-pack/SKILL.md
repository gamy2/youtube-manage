---
name: gemy-publish-pack
description: Creates the full publishing package for a YouTube Short, video, or TikTok - title options (for A/B testing), description, hashtags, tags, thumbnail text, pinned comment, and TikTok caption. Use this skill whenever the user says they made or finished a video and shares a script, topic, or idea, or asks for a title, description, tags, hashtags, thumbnail words, caption, or "everything for this video", even if they never say "publish pack". Works for Arabic channels (Egyptian Arabic) and English channels (ranking/fails compilations), and fact-checks claims about real products or news before writing.
---

# gemy-publish-pack

Turn a finished video (a script, a topic, or just a one-line idea) into a complete, copy-paste-ready publishing package.

You cannot upload or publish videos. Never imply you did. The user publishes in YouTube Studio / TikTok themselves; your job is to hand them everything to paste.

## Step 1 - Decide the language and audience (never skip)

Language follows the audience, not the user's chat language.

- **Arabic channel** (script is in Arabic, topic is dev/AI/self-development, audience is Arab): write title, description, tags, thumbnail text and pinned comment in **natural Egyptian Arabic**, the way a real person talks. Keep tech terms in English (Skills, Vibe Coding, Claude Code, ChatGPT). Never formal or "AI-sounding" Arabic.
- **English / US-targeted channel** (fails, ranking, funny moments): everything **100% English**. No Arabic in title, description, tags, comments, channel bio or captions, because mixed language pushes distribution to the wrong country.
- If unclear, infer from the script. Do not ask unless it is truly impossible to tell.

## Step 2 - Fact-check before writing (when the video makes claims)

If the script talks about a real product, tool, incident, person, or numbers (GitHub stars, counts, dates, "X did Y"):

1. Search the web for the claim before writing anything. Do not trust memory.
2. Tell the user what is confirmed and what is off, in a short table or list.
3. If a number could not be confirmed (stars, counts, versions), say so and tell them to check the source on the day they record and say "more than X" using the current number.
4. If the script says something slightly inaccurate (example: "it accessed my data" when the real report is "it kept copies of my data"), suggest a corrected rewrite of the exact lines.
5. Put the **official** link in the description when the video recommends a repo or tool, and warn against mirrors/re-uploads.

Skip this step for pure entertainment content with no factual claims (fails compilations).

## Step 3 - Produce the package

Always output every item below as separate copy-paste code blocks. Be complete; the user prefers finished deliverables over step-by-step guidance.

### Titles (give 2 by default, 4 if they ask for A/B testing)
- Each title must use a **different angle**, so the A/B test teaches something:
  - List/format: "3 Skills لازم تكون عندك..."
  - Payoff: "...والأخيرة جيش كامل"
  - Curiosity: "...(التالتة جنان)"
  - Pain point: "كفاية صرف توكن على الفاضي"
  - Warning/risk: "... حلو بس خطر ⚠️"
- Front-load the keyword or hook. One emoji max, at the end or the start.
- Ranking channels use the proven pattern: `Ranking [Best / Funniest / Worst] [Topic] Fails 😭`. Prefer **"Funniest"** when it fits, because "ranking funniest" has high search volume with low competition. Part 2s: add `(Part 2)`. Weekly compilations: `Ranking The Best Fails Of The Week 😭`.
- A/B test advice to include when relevant: YouTube Test & Compare allows up to 3 variants; change only the title and keep the same thumbnail; let it run until YouTube picks a winner.

### Description
1. Hook line (one sentence that says what the viewer gets).
2. The key content (the prompt, the list, the tip, the repo links), laid out so it can be copied.
3. A CTA that asks a question to drive comments ("أنهي واحدة هتجرّب الأول؟").
4. For compilations: a `Credits:` block (`@username (1)` ... `@username (6)`), and for Part 2s a "Watch Part 1" line.
5. Exactly **3 hashtags** at the end (one niche, one format/brand, one broad).

### Tags
- 7-15 tags, mixed: broad discovery, topic-specific, format ("ranking funniest", "ranking epic fails"), and the product/tool names.
- If keyword research tools are available (vidIQ or similar), check volume vs competition for the main keywords and prefer low-competition ones. Otherwise use judgment and say tags are unverified.

### Thumbnail text
- 3 words or fewer. Give 2 options, each with a suggested visual (face/freeze-frame, warning icon, repo logos stacked).
- Fails: reaction phrases ("THAT WENT WRONG 😭", "NO WAY 💀"). Dev/AI: bold claim or number ("٣ Skills 🔥", "خطر ⚠️").
- If they have brand colors, use them (e.g. lime green #7FFF00 + black for Polaro Funny). Warn about copyrighted faces/images.
- If asked, mock the thumbnail visually (HTML/SVG) in their brand colors; offer 3 layouts: split (clip + text), neon, big-number ranking.

### Pinned comment
One line asking a question, in the video's language.

### TikTok caption (only for fails/ranking or when they mention TikTok)
`[Title] + 4-5 hashtags`. Add: first comment in the same language, post in US prime time for US targeting, and use a fresh account (new account + VPN to a US server at signup) if the old account has an audience from the wrong country.

## Step 4 - Short, honest notes (max 3 bullets)

After the package, add only notes that change what the user does: hook timing (first 2 seconds), a before/after visual, a script line to tighten, or a risk (copyright credits, unverified numbers). No filler, no praise.

## Rules of thumb
- If the idea does not fit the channel's niche, say so plainly and suggest a separate channel; do not dilute a new channel's signal.
- Do not share the video to the wrong-country audience in the first 48 hours; let the algorithm cold-distribute.
- Rotate background music across 2-3 tracks; use royalty-free sources (YouTube Audio Library, Pixabay, Mixkit, Uppbeat).
- Compilations of Shorts into long-form: wait until there are enough Shorts for a real 8-10 minute video.
- Never invent stats, quotes, or links. If you do not have it, say so.
