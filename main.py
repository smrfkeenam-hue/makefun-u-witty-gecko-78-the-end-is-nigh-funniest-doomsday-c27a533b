import os
from pathlib import Path

ENTRY = (
    "29 February 2028: the calendar invents a day nobody budgeted for, "
    "and the universe, already overdrawn, forecloses."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
