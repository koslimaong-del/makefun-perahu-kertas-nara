#!/usr/bin/env python3
"""Perahu Kertas Nara — entry for make.fun bounty
"u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6"
(Cerita Pendek Terbaik untuk Animasi AI, $2).

Writes one original short story (703 characters, Indonesian) to
/output/entry.txt, as the bounty requires: 1-1000 characters of UTF-8
text. No network, no secrets, no dependencies — the story ships in
this repository (story.txt, mirrored in STORY below).
"""

import os
import sys

STORY = (
    "Setiap senja, Nara melipat perahu kertas dari surat-surat ayahnya "
    "yang tak pernah sampai. Ia meletakkannya di sungai, dan perahu itu "
    "berlayar sendiri, menyala seperti kunang-kunang.\n"
    "\n"
    "Suatu malam, satu perahu kembali \u2014 basah, robek, membawa sehelai "
    "rambut putih dan bau hujan dari negeri yang jauh. Di dalamnya, "
    'tulisan tangan ayahnya: "Aku melihat laut dari tempat yang tak '
    'bernama. Maafkan aku yang pulang terlambat."\n'
    "\n"
    "Nara tertawa sambil menangis. Ia melipat perahu terakhir dari surat "
    'itu dan menulis di sisinya: "Pulanglah, Ayah. Rumah masih menyala."\n'
    "\n"
    "Perahu itu meluncur, dan di kejauhan, di ujung sungai yang gelap, "
    "sebuah cahaya kecil menjawab \u2014 seperti bintang yang akhirnya "
    "ingat jalan pulang."
)


def load_story() -> str:
    """Prefer the shipped story.txt; fall back to the embedded copy."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "story.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read().strip("\n")
        if text:
            return text
    except OSError:
        pass
    return STORY


def main() -> int:
    story = load_story()
    chars = len(story)
    if not (1 <= chars <= 1000):
        print(f"ERROR: story is {chars} characters, must be 1-1000",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(story)
    print(f"Wrote {chars} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
