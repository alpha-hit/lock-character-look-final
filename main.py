"""Lock the Character, Lock the Look - final-round entry.

Candidates drafted in-session:
A) Custody-chain: never generate shot N from text alone; each shot inherits
   the last approved end-frame plus a verbatim ID/NEG block, one variable
   changed at a time, with a freeze-frame gate. CHOSEN: it attacks the real
   failure mode (drift compounding across cuts) and every rule is checkable.
B) Passport/ledger identity card with seed and voice stamps. REJECTED: too
   close to the round-2 angle and mostly static description, weak on
   shot-to-shot transitions.
C) Recipe-card / mise-en-place metaphor (ingredients, prep, plating).
   REJECTED: charming, but the metaphor eats characters and leaves lip-sync,
   negative locks and QC vague.
"""

import os
from pathlib import Path

FORMULA = """TOVA CUSTODY-LOCK: paste,never paraphrase
1 ID='Tova,9,clock apprentice,4.5 heads,round face,copper bob+white streak left,crescent scar left brow,teal oilskin #0F6B6E,3 brass buttons,red scarf,patched left boot,ink+cel'. Sheet:front/3-4/profile,6 faces,walk/run/point;3 hero frames.
2 SHOT=[ID]+[1 action]+[lens/height/move]+[place/light]+'same face/outfit/palette'. NEG='new hair,age shift,extra fingers,logo,text,photoreal,style shift'.
3 Seed 4177,image-to-video only:refs=sheet+last approved end-frame as next start-frame,weight .8,LoRA opt. Change 1 variable/shot;coat/scarf/props/bg locked.
4 Voice:1 clone,bright alto 210Hz,145wpm;record first,max12 words/4s,lip-sync to audio,check p/b/m closures;room tone+clock tick,-14LUFS,music -18dB under speech.
5 Gate frames 1/mid/last vs sheet:streak+scar+buttons+scarf+boot exact,else regen that shot,weight +.1. Upscale2x,24fps,1080x1920 H.264.
Fix:drift->tighter face crop;hands->give prop;flicker->less motion;voice->same 30s clone sample."""


def entry_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    output = Path("/output")
    if output.is_dir() and os.access(output, os.W_OK):
        return output / "entry.txt"
    return Path("./entry.txt")


def main() -> None:
    assert len(FORMULA) <= 1000, len(FORMULA)
    print(FORMULA)
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
