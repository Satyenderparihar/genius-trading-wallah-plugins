---
name: GTW-poster-collage-reel-edit
description: "Turn a video or voiceover into an animated poster-collage reel with cut-outs, green shapes, word-by-word text, match transitions and SFX. Use when the user hands over a video for this style."
---
# Poster-collage reel
Input: a video or audio file with speech. Output: 1080x1920, 60 fps MP4. Every 0.9-1.5 s the voice gets a new designed poster: about 9-10 posters in 12 s. The user tried slower and chose this reference speed, with 60 fps smoothness. Read `poster-collage-reel-edit/references/style.md` first: measured look, timing, transitions and sound.

The speaker's footage is not shown full screen in this style. Use the voice, and put the speaker in as a black-and-white cut-out (`grab`) in 1-3 scenes, normally the opening and the last one.

## Steps
1. **Setup** if missing: `pip install --break-system-packages faster-whisper rembg onnxruntime playwright scipy pillow`. Chromium is needed.
2. **Analyze**: `python3 poster-collage-reel-edit/scripts/poster_reel.py analyze in.mp4 work hi` (`en` for English). Gives word times and `keep` ranges. Remove retakes and fillers from `keep`; leave short pauses, transitions live in them. Never change the meaning. Whisper misspells Hinglish and names: correct from context, ask when unclear.
3. **Scenes**: split the script into phrases of 2-5 words. Each phrase is one scene with one picture that shows exactly what is said. Pick one key word per phrase.
4. **Pictures**: a DIFFERENT picture in every scene, never reuse one (`check` warns). List scene, words and picture idea, then look each one up in the browser: subject alone, plain background, large. Search several subjects, view them side by side, and reject look-alikes that show the wrong object. For a real edit, show them to the user and get approval first. Use the user's own, licensed or generated pictures; say so when a web picture's rights are unknown. `cutout pic.jpg pic.png` removes the background. Use pictures at least 900 px wide, with the whole object in frame. If the photo border cuts the object, place that side on the frame edge. View each cut-out.
5. **Plan**: write `plan.json` (below), run `check`, then `stills` and view the sheet. Fix text over busy areas, floating cut edges, wrong picture size, spelling.
6. **Render**: `render plan.json`, about 12 s per second of video at 60 fps. Always run it in the background and poll the log.
7. **Verify**: view frames through each transition and read `*_cues.txt`. Target -14 LUFS, true peak below -1 dBTP. Then deliver.

## plan.json
`anim` (default 0.7) is the length in seconds of every in and out animation: words, graphics and transitions. The user chose 0.7. `pace` (default 1.0) stretches only the stagger between small graphics. `fps` default 60. If the voice is fast, leave its pauses in or add 0.2-0.4 s between phrases rather than speeding up the pictures.
Times are seconds in the SOURCE file; paths are relative to plan.json; positions are for 1080x1920.
```json
{"source":"in.mp4","out":"reel.mp4","accent":"#007A43","keep":[[0,8.1]],"tail":0.9,"anim":0.7,"fps":60,
 "scenes":[
  {"at":0.0,"bg":"paper",
   "text":{"x":210,"y":390,"lines":[{"s":"every good idea"},{"s":"starts","key":true,"dx":150}],"t":[0,0.24,0.4,0.7]},
   "layers":[{"type":"ring","x":520,"y":1010,"r":430},{"type":"circle","x":640,"y":960,"r":330},
             {"type":"image","src":"cup.png","x":500,"y":1130,"w":820},{"type":"badge","x":120,"y":130,"text":"1"},
             {"type":"barcode","x":130,"y":1700}]},
  {"at":1.7,"in":"scroll","bg":"black",
   "text":{"x":290,"y":900,"lines":[{"s":"not about"},{"s":"luck","key":"bold","dx":30}],"t":[1.7,1.9,2.2]},
   "layers":[{"type":"image","src":"moon.png","x":150,"y":170,"w":900}],"hits":[[2.2,"drop"]]}]}
```
- `at`: first word of the scene. `t`: one time per word. `key`: `true` = big regular, `"bold"` = big bold, for the 2-3 strongest words of the reel. Lines accept `size`, `weight`, `color`, `dx`, `gap`. Text accepts `align`, `color`, `behind` (under the pictures).
- `in`: `pan` `panback` `scroll` `zoom` `swap` `push` `iris` `lift`. The start time is automatic; `lead` (seconds before `at`) and `tdur` override it.
- `bg`: `paper` `sage` `black` or a colour.
- **Match cut**: give a layer the same `id` in two neighbouring scenes and it stays and morphs while the rest changes. Always do this with the circle for `swap`, with frame corners and labels for `lift`, and with the hero picture and ghost words for `push`.
- Layers draw in list order: `image` (`src,x,y` centre, `w`, `from` bottom|left|right|top, `rot`, `flip`, `bw`:false for colour, `shadow`, `front`), `circle` (`x,y,r`), `rect` (`x,y,w,h`), `ghost` (`text,x,size,rows` or `y,color,blur`), `ring`, `line`, `corner` (`pos` tr|bl), `dots`, `handles`, `barcode`, `badge`, `tag`, `label` (`\n` for new lines, `align`). All accept `color`, `alpha`, `delay`.
- Sounds follow the transitions. `hits` adds `boom`, `drop` or `tick` at a time. `"sfx":false` turns all off, `"sfx_dir"` uses the user's own files with the same names. `"music":{"file":"m.mp3","below_voice_db":18}` is optional; the reference has none.
