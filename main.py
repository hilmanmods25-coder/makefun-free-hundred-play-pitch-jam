"""The Hundred-Play Pitch Jam — make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).

Deterministic, standard library only, no network, no input files.
"""

import os

ENTRY = 'Loopfall\nHook: A roguelike where every fall rewrites the level below you.\nCore loop: You drop through a collapsing tower, grabbing one upgrade per floor in the first 30 seconds.\nWhy replay: No two towers share a floor order, and each upgrade changes gravity, so every run plays differently.'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY if ENTRY.endswith("\n") else ENTRY + "\n")


if __name__ == "__main__":
    main()
