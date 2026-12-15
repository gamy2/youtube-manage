# Camera returns, emphasis, sound and reuse

The plain shot list remains valid. Add only the fields the edit needs. Example for a 22-second recording with aligned camera, separate narration and a still. Replace paths, durations, positions and rights with real ones.

~~~json
{
  "master": "mic.wav",
  "seconds": 22,
  "size": [1920,1080],
  "fps": "30000/1001",
  "cameras": {"front": {"src": "camera.mp4", "offset": 2.5}},
  "shots": [
    {"start":0,"kind":"video","camera":"front"},
    {"start":4,"kind":"image","src":"panel.png","motion":"push","anchor":[0.7,0.42],
      "focus":[{"start":4.6,"end":6,"style":"spot","rect":[0.61,0.37,0.18,0.1]}]},
    {"start":8,"kind":"video","camera":"front"}
  ],
  "sfx":[
    {"at":4.605,"type":"tap","peak_db":-24,"purpose":"Highlight the relevant field"}
  ]
}
~~~

## Sync and picture

- Map each continuous synced source by name in cameras. Offset is camera time minus master time at the same clap. Each camera shot seeks to its rounded start frame / fps + offset. A manual in conflicting by more than one frame is rejected. Insert shots still accept src and in. For a late camera cover the unavailable head with an insert. For drift or cuts within the master conform the camera first, or map separate synchronized sections with their own offsets. Compare matching mouth shapes or a transient at start, middle and end.
- For push or pull on a still, anchor is [x,y] in the fitted frame, each from 0 to 1. The anchor stays approximately fixed. Aim at the point named in the voice. Use hold for text. If the move would reveal empty margins, prepare a composed canvas.
- For focus choose box, underline or spot. Each rect is [left,top,width,height] normalized to the complete post-fit canvas including bars. Optional color is #RRGGBB, default #FFC85A. Measure on a reference without the effect using its actual pixel size. Start and end are absolute seconds on the film, end excluded. The filter runs after zoom and before the PNG overlay. It stays fixed to the canvas. Check for movement under it and reposition using shorter cues, or pre-render tracking. Protect actual control labels, face, subtitles and outcome. Review includes one frame before, first, middle, last and one after when available. Recheck after changes to crop, fit, font or resolution.
- Keep timing at the visible action. A cut on movement can use the continuous voice as a bridge. For a critical UI action, choose the actual event frame divided by fps for the sound's at.

## Sound

Use at most the cues that clarify cause and effect. Omit sfx entirely for a clean master. Do not add a second layer of effects already in a premix. Make a dry pass and a wet pass at comparable speech loudness. If dialogue loses a consonant, lower, move or remove the accent. Avoid repeated swishes between unrelated statements.

- Built-in tap, click, swish and reveal are generated locally from original short oscillators or filtered noise. The choice is editorial. For physical objects prefer a verified recording. To use a cleared short file add a row such as {"type":"file","src":"key.wav","credit":"Creator, URL, license, changes","in":0.1,"duration":0.4,"at":14.32,"peak_db":-25,"attack":0.055}. Keep permission evidence separately. The helper uses the first audio stream, converts to mono, and requires a duration between 0.01 and 12 seconds. For a stereo ambience or music bed prepare a separate premix.
- at is the target accent in absolute seconds. attack is optional and measured from the selected excerpt start. Without it the renderer aligns the strongest 5 ms energy window. It fades clipped boundaries. Check sound.json for head or tail cuts. Adjust by ear for soft attacks or multiple peaks. peak_db controls individual sample peaks before ducking, default −20 dBFS, range −60 to −3. Start lower under quiet speech. These are working choices, not platform requirements.
- film.py mix work/edit.json work/sound01 creates sfx.wav, mix.wav and sound.json for audition. The render command also builds these automatically from the original master. Do not point the same plan at mix.wav while leaving sfx enabled. The dry recording keys a compressor on effects. Already mixed noise and music can also trigger it. The mixed path measures true peak and attenuates the sum only when it exceeds −2 dBTP before AAC. Inspect gain, compare speech and check true peak after encoding. A missing reading or ≥0 dBTP fails encoded review on all paths. For a dry master above −1 dBTP, the helper trims to −2 dBTP before encoding. Inspect master.json for the original peak and any gain. Both paths check that the original audio has a signal. A signal might still be noise or music. Above −1 inspect headroom. No meter proves intelligibility.

## Revisions

Use film.py render work/edit-v2.json work/v02 --reuse work/v01 when work/v01 has picture.json and its parts folder. Video-only reuse depends on source and layer hashes, frame count, source in, framing, local effects, rate, dimensions and renderer version. Changed, missing or damaged parts are rebuilt. Keep prior versions immutable. Check picture.json for actual reuse, frame ranges and source positions. Store these in work outside the deliverable. Audio, subtitles and chapters are regenerated. Inspect both sides of changed shots. Timed effects can increase the number of review images, so budget for those and for an additional 48 kHz mono stem and stereo mix when using SFX.
 
## Screen plus presenter

For a real camera window, add the following field to a screen video or still shot. The named camera must already be synchronized in cameras.

~~~json
{"start":4,"kind":"video","src":"screen.mp4","in":33.5,
 "pip":{"camera":"front","rect":[0.68,0.06,0.28,0.28]},
 "focus":[{"start":5,"end":6.2,"rect":[0.15,0.32,0.25,0.1],"style":"underline"}]}
~~~

The inset uses the same master time and camera offset as a full-screen return. It lasts for the shot, retains the complete camera aspect inside the box and mutes the camera. Split the shot and advance screen in to change position or end it. The renderer draws focus on the base first, the presenter next and the optional PNG last. A focus collision or a short presenter input fails. Check that the inset does not cover unmarked controls or eyes, lower thirds or selectable subtitles. Inspect the first, middle and last presenter frames. For a moving cutout or tracked occlusion, pre-render a separate composition. Keep clean full-frame camera and screen sources.

## Optional dialogue restoration

If a take has steady noise, audition a short noisy passage, a quiet consonant, a breath and room tone. Use light restoration only if an equal-loudness comparison preserves articulation. Retain the untreated channel. [RNNoise](https://github.com/xiph/rnnoise) or [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) may help when already available. Verify the installed model's license and sample format. Measure any filter delay against a shared transient and compensate before syncing. Compare lip sync late in the edit. An aggressive gate can remove the beginning of a word. Check the final AAC again and retain the cleaner natural option.
