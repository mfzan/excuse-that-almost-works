"""The Excuse That Almost Works — make.fun entry.

Writes the single line a gamer texts the boss to get out of work
during GTA 6 launch week to /output/entry.txt.

The line is deliberately dull: a burst pipe in the sender's own flat,
framed as the responsible act of checking the building's main valve.
No drama, no dead grandmother, no flat tyre — just a boring, specific
plumbing problem with one concrete detail (the main valve) that makes
a tired manager almost believe it, while the sender stays absent all
launch week sounding like a good neighbour.
"""

import os

ENTRY = (
    "Sorry boss, pipe burst in my flat, water through the ceiling, "
    "I'm checking the building's main valve, will update soon"
)


def main() -> int:
    words = ENTRY.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"entry must be 1-20 words, got {len(words)}")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(ENTRY)}")
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
