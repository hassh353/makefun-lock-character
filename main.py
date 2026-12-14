"""Entry for make.fun bounty "Lock the Character, Lock the Look".

Writes a reusable AI-video character-consistency formula (<=1000 chars)
to /output/entry.txt (UTF-8) and prints it to stdout.
"""

import os

# The formula is written to be copied verbatim into any AI-video workflow:
# every step is an instruction another creator can execute end-to-end,
# compressed with abbreviations so the whole recipe fits the gate.
FORMULA = """LOCK CHARACTER, LOCK LOOK
1 REF SHEET:gen hero>front/3-4/profile/full/expr/detail,plain bg/light.Anchors verbatim:face/eyes/nose/mole,hair cut/color,outfit+shoes,hex palette,height/proportions,sig.prop.Save CHAR+refs/.
2 PROMPT/SHOT:"[character anchors],[act+emotion],[place/time],[cam:lens/angle/move],[lighting],[style/grade],9:16" Neg:"diff face,extra fingers,morph clothes,logo,text,blur" 1 act,3-5s/shot.
3 CONTINUITY:lock seed/model;2-4 ref images(face/full/prev-end);LoRA/adapter if repeats;lock wardrobe/prop/bg palette;board+shotlist;start=prev end frame;match eyeline,cut on action.
4 SOUND:1 voice profile(clone/TTS:pitch/pace/accent);dialog 2.5w/s+pauses;VO 1st>lip-sync;ambience -24dB,music -18dB under VO,SFX on beats.
5 QC/EXPORT:frames vs ref(face/hands/outfit);artifacts:inpaint/regen;deflicker,frame-interp 24/30fps,upscale 1080x1920 last;H.264,-14LUFS,caps burned+sidecar.
FIX:drift:ref↑,denoise↓;morph:short/simple shot;sync off:re-time VO;flicker:same seed/light+deflicker."""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def entry_text() -> str:
    """Return the final formula text."""
    return FORMULA


def validate(text: str) -> bool:
    """Gate: non-empty, at most 1000 characters."""
    return bool(text.strip()) and len(text) <= MAX_CHARS


def main() -> None:
    text = entry_text()
    assert validate(text), f"Entry failed validation ({len(text)} chars)"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except (PermissionError, OSError):
        pass
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
