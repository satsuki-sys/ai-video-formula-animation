"""Write the AI animation video formula to /output/entry.txt.

Deterministic: the entry text is a constant; repeated runs produce
byte-identical output. No network, no secrets, no files outside the repo.
"""

import os

ENTRY = """FORMULA: LOCK CHARACTER, SOUND, QUALITY
TEMPLATE: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]; seed 42; ref milo.png every prompt.
CHAR (verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf.
TOOLS: Midjourney stills → Runway Gen-4 video → ElevenLabs voice → CapCut edit → Topaz upscale.
FLOW: 1 sheet+ref still 2 seed-locked stills 3 image-to-video 4 voice+SFX+score 5 edit+upscale 6 QC vs sheet.
SETTINGS: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 3/10, slow push-in.
SOUND: one ElevenLabs voice/character; Milo warm meow, voice ID fixed; SFX soft rain -18dB; MUSIC gentle piano 60bpm, one track, duck -6dB under meow.
S1: Milo walks alone, gentle rain, lantern unlit.
S2: lantern glows warm gold, rain turns to sparkles, light spills on Milo.
S3: Milo shares light with friends under one big umbrella, all smiling.
CARRY-OVER: next scene starts from previous last frame + same seed, sheet, ref, voice, track; check eyes/scarf/light each cut."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
