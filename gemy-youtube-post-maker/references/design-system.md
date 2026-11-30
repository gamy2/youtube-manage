# Design system

- Canvas 1080 × 1080 px with 90 px safe margins.
- Charcoal `#22241E` background, cream `#F4EDD8` text and card fill, olive `#404827` text on cards, and honey `#FFC85A` emphasis. Use a honey marker behind olive text on cream. Use honey text for emphasis on charcoal.
- Tajawal for content and Amiri for salawat. The renderer uses Amiri throughout when Pillow lacks RAQM support for Arabic shaping. Use 35 px card radii, Western digits, and no gradients, drop shadows, or emoji. Preview the set at 360 px wide.
- Put emphasis markers around one complete word or phrase per content slide, separated by spaces when next to other words. Put punctuation outside the highlighted phrase when it can sit on a separate unmarked run, or omit it. For mixed Arabic and Latin copy, highlight a self-contained phrase and verify the reading order on the preview.

## Spec

Save UTF-8 JSON with a `slides` array containing 2–5 content slide objects in upload order. Every slide requires `type` and `title`. Set an optional `channel` string to show the channel name on the final CTA.

| Type | Other fields | Layout |
| --- | --- | --- |
| `cover` | Optional `kicker` and `body` | Hook on charcoal with an optional kicker and subtitle |
| `point` | Required `body` | Numbered cream card |
| `list` | Required `items` array of 2–4 strings, optional `body` | Headline and numbered cream rows |
| `illustration` | Required `image`, optional `body` | Rounded illustration and cream label card |
| `comparison` | Required `image` and `body` | Stacked artwork with two centered cream labels. `title` labels the top scene, `body` labels the bottom. |

For a comparison, supply one square artwork with top and bottom panels of equal size. The cream divider sits at mid-height. Leave space for labels at x 300–780, y 420–512 and y 898–990. Use up to five short words per label. For a two-minute-rule series, repeat `"title": "أول دقيقتين"` and `"body": "وصلت"` while changing the examples.

Use paths such as `art/01.png` for illustration files, relative to the spec. Art is cropped to fit the 900 × 570 px frame, so center the subject with room around it. The word limits are 10 for a cover title, 8 for other titles and list items, 6 for a kicker, and 22 for body copy. Shorten copy if lines feel crowded even within these limits.

The render writes `out/01.png` onward and a separate `out/_preview.png`. The numbered files make up the upload set.
