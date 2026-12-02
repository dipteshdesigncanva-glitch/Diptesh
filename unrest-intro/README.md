# Unrest — Introduction Video

Motion-graphics product intro for **Unrest** ("Your Campus. Your Network."), built with HyperFrames (HTML + GSAP), 1920×1080, 65 s, with an AI voiceover and an original synthesized score.

## Structure
- `index.html` — the full composition (10 scenes timed to the voiceover's word timings)
- `vo/` — voiceover script (`lines.txt`) and per-line Kokoro TTS takes (voice `af_heart`, speed 1.05)
- `audio/` — `vo_track.wav` (voiceover on the timeline), `final_mix.m4a` (voice + music + SFX, -14 LUFS), `words.json` (word timings)
- `scripts/` — `build_vo.py` (places VO lines), `words.py` (word timings), `score.py` (music, SFX, ducking, mix)
- `assets/` — logos, app screenshots, fonts and GSAP (bundled locally); footage MP4s are git-ignored
- `renders/` — final output

## Rebuild
1. Download the Drive folder, then convert footage into `assets/media/` (event1–7.mp4 from Events/*.MOV at 1920×1080; app recordings to H.264).
2. `python3 scripts/build_vo.py && python3 scripts/score.py` (then loudnorm to `audio/final_mix.m4a`)
3. `npx hyperframes check && npx hyperframes render --quality delivery --output renders/Unrest_Intro_1080p.mp4`
