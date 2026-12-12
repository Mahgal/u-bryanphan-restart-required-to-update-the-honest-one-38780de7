"""Restart Required to Update: The Honest One-Line Popup. Writes one entry line to /output/entry.txt."""
import os
LINE = 'Restart required to install updates. Your 40 unsaved tabs are not coming back. They knew the risks. You have 10 seconds to say goodbye.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
