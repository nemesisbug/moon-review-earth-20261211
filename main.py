"""Write the one-line entry to the output directory."""

import os
from pathlib import Path

ENTRY = "After 4 billion years of your tides and city lights, my review is simple: the only species that ever looked back stopped looking up."

def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
