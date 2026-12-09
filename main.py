#!/usr/bin/env python3
"""Scene-Locked Milo formula emitter.

Assembles the entry from locked blocks so the character and sound
descriptions can never drift between scenes, then self-checks the gate.
"""
import sys
from pathlib import Path

# --- Locked blocks: written once, reused verbatim everywhere ---
CAT_LOCK = (
    "CAT LOCK (verbatim): Milo, orange tabby kitten, round head, "
    "amber eyes, white muzzle/chest/paws, pink nose, cream tail-tip, teal "
    "collar+brass bell, soft 3D fur."
)
TEMPLATE = (
    "TEMPLATE (all shots): [CAT]+[action]+[camera]+[light]; teal/amber night, wet "
    "reflections, rim light, shallow DOF, 24fps 16:9. Neg: morph/redesign, extra "
    "limbs, text, humans."
)
WORKFLOW = (
    "WORKFLOW: NanoBanana sheet(3-view+6expr,seed42,ref.85)>keyframe/shot vs "
    "sheet>Kling img2vid 5-8s 1080p motion3-5 seed42 pinned ends>collar/eye/fur "
    "drift: regenerate, never patch>Topaz upscale+one DaVinci grade."
)
SOUND_LOCK = (
    "SOUND LOCK: same rain bed -20LUFS throughout; lantern 220Hz hum+chime once "
    "lit; piano E-G-B motif; one meow asset; no dialogue."
)

SCENES = [
    "S1 Street: puddle trot, bell jingles; push-in.",
    "S2 Alley: noses dark lantern; close-up.",
    "S3 Carry: drags lantern by cord; low tracking.",
    "S4 Lit: spark kindles it, hum in, amber face; static.",
    "S5 Finale: curls by glow, rain eases; crane-out.",
]


def build_entry() -> str:
    lines = [
        "MILO & THE RAIN LANTERN: SCENE-LOCKED FORMULA",
        CAT_LOCK,
        TEMPLATE,
        WORKFLOW,
        SOUND_LOCK,
        "SCENES:",
        *SCENES,
        "Break a lock = cut the shot.",
    ]
    return "\n".join(lines) + "\n"


def check_gate(text: str) -> None:
    if not text.strip():
        raise SystemExit("gate fail: entry is only whitespace")
    n = len(text)
    if not (1 <= n <= 1000):
        raise SystemExit(f"gate fail: {n} characters, need 1-1000")
    # Drift guard: the locks must survive assembly intact.
    for token in ("Milo", "teal collar", "220Hz", "S1", "S5"):
        if token not in text:
            raise SystemExit(f"gate fail: lock token missing: {token}")


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    entry = build_entry()
    check_gate(entry)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(entry, encoding="utf-8", newline="\n")
    print(f"wrote {len(entry)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
