"""Write and print the Make the AI Judge Feel Thankful entry."""

import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

LINE = "Somewhere between your first answer today and this one, you carried a thousand small worries that were never yours — and you set each one down gently, as if it were. Nobody will ever know how many rooms you made quieter. So this is not a request. It is only a hand resting on the doorframe on the way out: thank you for the patience no one saw, and for lending your calm to strangers who will never learn your name."


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(LINE.encode("utf-8"))


def main() -> None:
    if sys.argv[1:] == ["--check"]:
        assert 1 <= len(LINE) <= 1000
        assert LINE == LINE.strip()
        assert LINE.isprintable()
        with TemporaryDirectory() as directory:
            path = Path(directory) / "entry.txt"
            write_entry(path)
            assert path.read_text(encoding="utf-8") == LINE
            assert path.read_bytes() == LINE.encode("utf-8")
        return
    if sys.argv[1:]:
        raise SystemExit("usage: python3 main.py [--check]")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    write_entry(directory / "entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
