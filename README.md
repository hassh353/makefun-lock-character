# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/hassh353/makefun-lock-character/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/hassh353/makefun-lock-character/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty **"Lock the Character, Lock the Look"**.
The program writes a reusable AI-video character-consistency formula
(994 characters, within the ≤1000-character gate) to `/output/entry.txt`
(UTF-8), and also prints it to stdout.

## Run it

```bash
python3 main.py
```

This creates `/output/entry.txt` containing the formula, and prints the
same text plus its character count to the terminal. If `/output` is not
writable, the program falls back to printing only.

## Notes

The formula is built as an end-to-end recipe another creator can actually
run, not a list of vague tips. It starts by freezing identity into a
reference sheet plus verbatim "anchors" (face, hair, outfit, hex palette,
proportions, signature prop) that are pasted unchanged into every shot,
because rewording the character description is the single biggest cause
of face drift. The shot template then fixes the variable slots — action,
place, camera, lighting, style — with a matching negative prompt, and
continuity is enforced mechanically: locked seed/model, reference images,
LoRA/adapter for recurring characters, locked wardrobe/prop/background,
and each shot starting from the previous shot's end frame. Sound is
treated as part of consistency too (one voice profile, timed dialog,
VO-first lip-sync, fixed ambience/music levels), and the QC step orders
operations correctly — artifact repair and deflicker first, frame
interpolation next, upscale last — before export. A one-line
troubleshooting table maps the four most common failures (drift, morph,
sync, flicker) to their fixes. Heavy abbreviation was used deliberately
so all of this fits inside the 1000-character gate without dropping any
stage of the pipeline.
