"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Public notes, weighed: blackcurrant 1.2, pear 0.8, iris 1.6, jasmine 1.2, orange blossom 0.9, praline 1.4, vanilla 1.2, patchouli 0.8, tonka 0.9. Ten grams into 40 g alcohol, macerate four weeks. A patch test is 24 hours on the inner wrist, and that is the whole safety brief."


def resolve_output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = Path(resolve_output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
