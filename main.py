"""Write the fridge light's 3 a.m. confession to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I lit you eating Mom's cold lasagna at 3 a.m., mumbling "
    "'just evening the corners'—at breakfast you'll blame Dad again; "
    "he always apologizes to the pan."
)


def main() -> None:
    # The brief caps the line at 160 characters; fail loudly if it ever grows.
    assert len(LINE) <= 160, f"line is {len(LINE)} chars, over the 160 cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
