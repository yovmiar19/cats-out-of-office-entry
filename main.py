"""Cat's Out-of-Office entry.

Writes one line: the out-of-office auto-reply a cat sets up while
its owner is away on vacation.
"""

import os

LINE = (
    "I'm the cat. My human's on vacation. Your message is noted, "
    "judged, and being sat on — I'll move when the sunbeam does."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
