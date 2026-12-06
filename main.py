"""Write the AI animation video formula to the output directory.

Deterministic: the entry text is a constant; repeated runs produce
byte-identical output. No network, no secrets, no files outside the repo.
"""

from pathlib import Path
import os

# One line per formula line; joined with "\n" (no trailing newline).
FORMULA_LINES = (
    "FORMULA: LOCK CHARACTER, SOUND, QUALITY",
    "TEMPLATE: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]; seed 42; ref milo.png every prompt.",
    "CHAR (verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf.",
    "TOOLS: Midjourney stills → Runway Gen-4 video → ElevenLabs voice → CapCut edit → Topaz upscale.",
    "FLOW: 1 sheet+ref still 2 seed-locked stills 3 image-to-video 4 voice+SFX+score 5 edit+upscale 6 QC vs sheet.",
    "SETTINGS: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 3/10, slow push-in.",
    "SOUND: one ElevenLabs voice/character; Milo warm meow, voice ID fixed; SFX soft rain -18dB; MUSIC gentle piano 60bpm, one track, duck -6dB under meow.",
    "S1: Milo walks alone, gentle rain, lantern unlit.",
    "S2: lantern glows warm gold, rain turns to sparkles, light spills on Milo.",
    "S3: Milo shares light with friends under one big umbrella, all smiling.",
    "CARRY-OVER: next scene starts from previous last frame + same seed, sheet, ref, voice, track; check eyes/scarf/light each cut.",
)


def build_entry() -> str:
    return "\n".join(FORMULA_LINES)


def write_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).expanduser()
    write_entry(out_dir / "entry.txt", build_entry())


if __name__ == "__main__":
    main()
