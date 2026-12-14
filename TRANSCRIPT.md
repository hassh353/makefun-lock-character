# Transcript — Lock the Character, Lock the Look

Honest build log for this entry (make.fun slug
`u-jackxyz72-lock-the-character-lock-the-look-5384e976`).

## What was asked

Write `main.py` that outputs a reusable AI-video character-consistency
formula of at most 1000 characters to `/output/entry.txt`, covering:
character reference sheet + identity anchors (face, hair, outfit, palette,
proportions); a scene/shot prompt template (character, action, camera,
lighting, style, negative prompt); continuity (seed, reference images,
LoRA/adapter, wardrobe/prop/background, multi-shot transitions); sound
(voice profile, dialog timing, lip-sync, ambience, music/SFX); QC
(upscale, frame interpolation, artifacts/flicker, export); and brief
troubleshooting. Plus README with the three live make.fun badges, an
SPDX-headed MIT LICENSE, this transcript, and TEST_RESULTS.md.
No GitHub repo creation and no submission in this step.

## How it was built

1. Checked the existing `projects/ai-laughs/` entry for the exact badge
   URL pattern, LICENSE format, and `main.py` structure.
2. Wrote the formula myself as five numbered steps plus a FIX line, then
   iterated against the character gate by actually running the program:
   - v1 (full prose): 1526 chars — assertion failed, far over gate.
   - v2 (abbreviated): 1096 chars — still over.
   - v3 (tighter abbreviations, added explicit "artifacts"/"dialog"
     wording): 1031 chars — still over.
   - v4 (further compression): 988 chars — passed.
   - v5 (spent remaining headroom clarifying "refs" → "ref images"):
     994 chars — final.
3. Each revision was a real edit to `main.py` followed by a fresh run;
   the program asserts `len(text) <= 1000` before writing, so an
   over-length formula cannot be emitted silently.
4. Ran a local gate check against `/output/entry.txt`: character count,
   line count, and presence of every required topic keyword.

## Design choices

- Anchors are "verbatim" because rewording a character description per
  shot is the main cause of identity drift; the formula makes the
  character block a constant and only varies action/place/camera.
- Concrete numbers instead of adjectives: 3–5s shots, 2.5 words/sec
  dialog, ambience −24dB, music −18dB under VO, −14 LUFS export,
  1080×1920 upscale — so another creator can execute it as-is.
- QC order matters: repair artifacts and deflicker before frame
  interpolation, upscale last, so defects are not baked in at high res.
- Troubleshooting is a symptom→fix table (drift/morph/sync/flicker),
  the four failures that actually break character consistency.

## Status

Local build complete and gate-tested. Repository creation and make.fun
submission were explicitly out of scope for this step and were not done.
