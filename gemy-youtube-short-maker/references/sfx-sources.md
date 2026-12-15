# Finding and timing sound effects for a Short

For a sound revision, work from the original voice and the accepted cue timeline. Preserve the cut, captions and speech rate. Replace the old cue layer and export a separate version. With an approved MP4, copy the video stream when possible. Keep stems and source notes in the project.

## Pick a source for each job

- [Clipwing real-sfx](https://github.com/Clipwing/skills/tree/main/skills/real-sfx) covers recorded libraries, action matching and cue placement. For physical movements, start with a recording of the matching material. Try a key downstroke for a keycap, a latch for a padlock and a brisk swipe for a sliding panel. The bundled uisfx collection is useful for interface feedback. Check the audio license in the pack.
- [Openverse](https://openverse.org/) and [openverse-sfx](https://github.com/varnan-tech/opendirectory/tree/main/skills/openverse-sfx) help locate licensed recordings. For example, search [CC0 mechanical keyboards](https://api.openverse.org/v1/audio/?q=mechanical+keyboard&license=cc0&source=freesound&page_size=10). Shortlist once per sound family. Verify the creator, source page, permitted use and license for the selected recording. Keep attribution, URL, license and edits with each cue. Prefer CC0 for easy reuse. Deliver required credit text with the export.
- [Leonxlnx Earshot](https://github.com/Leonxlnx/earshot/tree/main/skills/earshot) can generate a missing accent locally when synthesis fits the brief. Use the GitHub project, since the similarly named PyPI package is unrelated. If available, try `earshot sfx list --category pro_impact`, then `earshot sfx render pro_impact/short -o hit.wav`. Inspect the measured attack and audition the tail. Skip synthesized additions when the user wants recordings only.

These are complementary references. Use the appropriate parts for the job. A local library, a licensed search result or an original sound can cover a missing tool. Keep private source audio and video local.

## Choose and verify the cues

For trend requests, check recent Shorts and editing breakdowns in the target niche. Identify recurring sounds and the visible actions they emphasize. Find cleared equivalents. A popular compilation alone cannot establish a trend ranking or permission to reuse its audio.

Compare takes against the voice at the same playback level. Try a short impact with one crisp transient for the hook, a rising sequence of taps for progress, a brief inward sweep for collapsing content, and a distinct resolution for the payoff. Reserve weight for major reveals. Vary repeated cues, shorten ringing tails and leave space around consonants.

Measure the strongest short energy window of each processed take, then offset its start to place that accent at the visual contact. Fade cut edges. Check the exported AAC in mono for intelligibility, loudness and true peak. Compare against the previous mix at the opening, quickest action, biggest reveal and loop. For SFX-only changes, verify the video stream and duration against the approved cut.
