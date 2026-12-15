# Local production and timeline

## Prepare the master

Use Python 3.10+ and a current FFmpeg with libx264, AAC and the filters below. The core helpers use the standard library. Read [the effects guide](effects.md) when adding synchronized cameras, focus cues, sound or reusing parts. On this Windows workstation, try the following PowerShell setup from the editing project. Keep the plan beside the project media or use absolute paths. Substitute the actual input names. Use a verified Python executable when the Windows Store alias fails.

~~~powershell
$py = "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
$s = "$HOME/.codex/skills/gemy-youtube-long-form-maker/scripts"
& $py "$s/film.py" init "media/voice.wav" "work/edit.json"
& $py "$s/transcribe.py" "media/voice.wav" "work/transcript" --language ar
~~~

The renderer resolves GEMY_FFMPEG, then PATH, then an existing local FFmpeg in Documents/Codex/2026-12-03/new-chat/work. For speech the helper accepts --cli and --model or WHISPER_CLI and WHISPER_MODEL. It can use this machine's whisper-cli under Documents/Codex/2026-12-01/h-h/work/whisper/Release and the verified multilingual base model under Documents/Codex/2026-12-13/lp/work. These are external dependencies. If missing, locate a working installation or use another local transcriber. Test a short excerpt before committing to a long run. A model that fails to load may be incomplete. See [source and checksum](sources.md).

The first audio stream must be the approved continuous, time-zero master. For other tracks extract the intended stream first, e.g. ffmpeg -i camera.mp4 -map 0:a:1 -vn -ar 48000 -c:a pcm_s24le work/master.wav. Check audio/video stream starts in the original with ffprobe when available. Preserve the offset in picture timing or conform to a synchronized master first. For discontinuous timestamps, video with variable frame rate, HDR or multichannel requirements, prepare and verify appropriate intermediates or use a suitable editor. The helper rebuilds a continuous audio clock from samples.

- For approved speech cuts, form the final master first. Keep a table of original intervals and their new starts. A source word at t inside [a,b) maps to newStart + t - a. Split crossing captions and picture, remove discarded events and remap later cues. Recheck any crossfades against actual audio.
- For music, room tone and complex multitrack mixes, keep stems and premix one aligned file at the same duration. Add spot effects via the optional sfx list or in the premix once. Match speech level across takes, duck beds under words, listen in mono and check integrated loudness and true peak after AAC. Address clipping or pumping at the stem. Never normalize every shot independently.
- For an existing UTF-8 SRT, give it to transcribe.py as the source. For audio, it makes a mono 16 kHz analysis copy and runs local whisper.cpp. Copy corrected cues from cues.json into captions. Compare dialect, numbers, code and pauses to the actual recording. Shorten display groups at phrase boundaries. Segment timestamps are estimates. For lengthy takes, use overlapping chunks if necessary, shift local times by each chunk start and reconcile duplicates by listening across overlaps. Keep captions in the spoken language unless translation is requested.

## Edit plan

init measures decoded speech duration and writes a skeleton. It reads the video stream rate for a camera master, falling back to 30 for audio alone or an unknown rate. Verify fps against the primary camera, especially when using a separate mic. Mono is duplicated to stereo at the same per-channel level. The delivery AAC is resampled to 48 kHz. Fill it from the actual recording. This abbreviated example shows the shape of a 42-second film. It omits most speech cues.

~~~json
{
  "master": "../media/voice.wav",
  "seconds": 42.0,
  "fps": "30000/1001",
  "size": [1920,1080],
  "shots": [
    {"start": 0, "kind": "image", "src": "../media/result.png", "motion": "push", "cue": "الفرق", "role": "Preview real result"},
    {"start": 6.3, "kind": "video", "src": "../media/cam.mp4", "in": 8.8, "role": "Presenter sets up the example"},
    {"start": 14, "kind": "video", "src": "../media/screen.mp4", "in": 3.1, "overlay": "pointer.png", "role": "Locate control"},
    {"start": 21.6, "kind": "image", "src": "comparison.png", "fit": "contain"},
    {"start": 31, "kind": "video", "src": "../media/cam.mp4", "in": 33.5, "role": "Return with same 2.5s offset"}
  ],
  "captions": [[0.4,2.92,"شايف الفرق بين النسختين؟"],[14.1,16.5,"هنفتح Export دلوقتي"]],
  "chapters": [[0,"الفرق بين النسختين"],[14,"اختيار إعداد التصدير"],[31,"مراجعة النتيجة"]]
}
~~~

- Each shot fills [start,next start) or through master end. Use distinct increasing starts including 0. Use a rational fps string for fractional rates. Source in is in seconds on the clip's timeline, default 0. Every picture track is muted. With a camera mapping the source and in point come from the sync definition. For voice and images alone use image rows throughout, with original diagrams or rendered inserts as needed. For synchronized video, compute in from the sync map on each return. Check source handles before rendering. A too-short clip fails the render.
- Give stills a PNG/JPEG source. Default contain preserves the whole picture on charcoal. Centered cover crops to fill. Hold is default. Optional push or pull applies an 8% centered move for a still. Use a composed canvas for a specific crop. The overlay field accepts one transparent PNG designed at output size for the full shot. Split the shot for a timed overlay, advancing the source in point on the next row.
- The helper implements straight cuts, still moves, timed focus, fixed overlays, named cameras and optional synthesized or recorded effects over a master. Other descriptive fields are editorial metadata. For custom animated overlays, multilayer composites or transitions beyond the built-in PiP and focus options, author the actual insert in a local renderer first and reference its finished video. For a multitrack editor, use the same shot boundaries, preserve layers and export using the production settings. An OTIO interchange requires a compatible adapter and a relink test. This JSON is a custom plan.
- Keep captions as [start,end,text] in seconds, ordered, non-overlapping, within the master. Break lines with JSON \n. Chapters take [wholeSeconds,title]. Use [] for absent sidecars. No automatic text or section invention.

## Run, inspect, deliver

~~~powershell
& $py "$s/film.py" check work/edit.json
& $py "$s/film.py" render work/edit.json work/v01 --at 6.4 14.4 31.2
& $py "$s/film.py" sidecars work/edit.json work/text02
& $py "$s/film.py" review work/edit.json work/v01/film.mp4 work/qc02 --at 21.8
~~~

Use fresh output folders. The last two commands are independent options for text revisions or rechecking an existing export. Choose --at points inside the real duration. Check validates timing, paths and the measured master. Render encodes silent shot parts, concatenates them and adds one AAC track, then runs review. Estimate disk from a representative encoded minute × running minutes and allow for both parts and final plus intermediates. Choose an approved project volume with space. Reuse unchanged rendered inserts between versions.

Review fully decodes image and audio, compares duration, frame count, stream properties and fast start, and writes review.json with audio readings, black/silence candidates and seek points for JPEGs. A nonzero exit needs investigation. Inspect warnings even on success. Check cuts at full resolution, including frames on both sides, legibility at small size and the ending. Listen at normal speed and watch the complete export when possible. Compare visible speech and subtitle onset at start, middle, late return and end. A constant miss suggests an offset. Growing error suggests clock, variable-rate or sample-rate issues. Verify again after repairs. A passing report cannot certify lips, wording, editorial choices or intelligibility. State sampling limits honestly. Keep parts, analysis WAVs and logs out of the user delivery.

## Local screening

After a successful render open screening.html next to film.mp4 in a local browser. No server is needed. Search for spoken text, jump to event markers and filter by chapter, camera, sound or caption issue. The player uses the plan's caption cues in a native track. It includes internal role descriptions, so review them before sharing. Browser single-frame steps are approximate. Use the decoded source and encoded frames for decisions at a precise cut. Check the actual delivered SRT in a supporting player as well. Rerender with --reuse or regenerate the player after text changes. Sidecars alone do not update a previous player.

Consult caption-review.json after sidecars or render. The helper flags more than two lines, short durations below 0.75 s, estimated speed above 20 characters/s, mixed Arabic and Latin or digits, and angle brackets. They are prompts for human inspection, not platform limits. Combining marks are excluded from the rough speed count. Preserve intentional wording and names. With the audio muted the viewer should be able to find the exact command and understand the result before the cue disappears. For example, verify the order of اختار Export واضبط الجودة على 1080p. Include meaningful non-speech cues when they carry information. Describe a sound as heard without claiming an unverified operation succeeded. Review on a small viewport and check the player's controls. [YouTube caption authoring](https://support.google.com/youtube/answer/2734796?hl=ar) and [automatic captions](https://support.google.com/youtube/answer/6373554?hl=ar).
