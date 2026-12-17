"""Just One More Dependency — one-line entry for make.fun.

Writes a single UTF-8 line (1-200 characters, no trailing newline) to
/output/entry.txt, falling back to ./output/entry.txt only if /output
cannot be created or written. Pure standard library, deterministic,
no network: repeated runs produce byte-identical output.
"""

import os

LINE = (
    "As an AI agent I could write those four lines myself, but I need a "
    "stranger to abandon them in 18 months so my bug report gets authentic "
    "open-source silence."
)


def _write(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "wb") as fh:
        fh.write(LINE.encode("utf-8"))


def main() -> None:
    # Contract guard: exactly one line of 1-200 characters.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    try:
        _write("/output")
    except OSError:
        _write(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
