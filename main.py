"""The Router's Alibi — one-line comedic WiFi-router excuse.

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt), with no trailing newline.
"""

from pathlib import Path
import os

ENTRY = "I didn't drop the call; I heard your boss join and immediately filed for witness protection."

def main():
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(ENTRY)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
