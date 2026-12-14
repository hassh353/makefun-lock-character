# Test Results — Lock the Character, Lock the Look

Local gate test, run 2026-12-14 (Asia/Jakarta).

## Command

```bash
cd ~/workspace/make-fun-bounty-hunter/projects/lock-character
python3 main.py
```

## Iteration history (real runs, assertion in main.py enforces ≤1000)

| Version | Characters | Result |
|---|---|---|
| v1 full prose | 1526 | FAIL — over gate |
| v2 abbreviated | 1096 | FAIL — over gate |
| v3 tighter + artifacts/dialog wording | 1031 | FAIL — over gate |
| v4 compressed | 988 | PASS |
| v5 final ("ref images" clarified) | 994 | PASS |

## Final gate check on /output/entry.txt

- Exit code: 0
- Formula length (stripped): **994 characters** (gate ≤1000) ✅
- File length including trailing newline: 995 characters ✅
- Lines: 7 (title + 5 numbered steps + FIX line)
- Encoding: UTF-8 (993 bytes before final edit; arrows ↑/↓ included)

## Required-topic coverage check

All present in the output text ✅:
reference sheet, identity anchors, face, hair, outfit, palette,
proportions, prompt/shot template, character, action/emotion, camera,
lighting, style/grade, negative prompt, seed, reference images,
LoRA/adapter, wardrobe/prop/background, multi-shot transition
(prev end frame, cut on action), voice profile, dialog timing (2.5w/s),
lip-sync, ambience, music, SFX, upscale, frame interpolation,
artifacts, flicker/deflicker, export (H.264, −14 LUFS), troubleshooting
(FIX line).

## Output

```text
LOCK CHARACTER, LOCK LOOK
1 REF SHEET:gen hero>front/3-4/profile/full/expr/detail,plain bg/light.Anchors verbatim:face/eyes/nose/mole,hair cut/color,outfit+shoes,hex palette,height/proportions,sig.prop.Save CHAR+refs/.
2 PROMPT/SHOT:"[character anchors],[act+emotion],[place/time],[cam:lens/angle/move],[lighting],[style/grade],9:16" Neg:"diff face,extra fingers,morph clothes,logo,text,blur" 1 act,3-5s/shot.
3 CONTINUITY:lock seed/model;2-4 ref images(face/full/prev-end);LoRA/adapter if repeats;lock wardrobe/prop/bg palette;board+shotlist;start=prev end frame;match eyeline,cut on action.
4 SOUND:1 voice profile(clone/TTS:pitch/pace/accent);dialog 2.5w/s+pauses;VO 1st>lip-sync;ambience -24dB,music -18dB under VO,SFX on beats.
5 QC/EXPORT:frames vs ref(face/hands/outfit);artifacts:inpaint/regen;deflicker,frame-interp 24/30fps,upscale 1080x1920 last;H.264,-14LUFS,caps burned+sidecar.
FIX:drift:ref↑,denoise↓;morph:short/simple shot;sync off:re-time VO;flicker:same seed/light+deflicker.
```
