"""One Good Decision: a phone at 3% battery gives its final status report."""

import os

# Gate: /output/entry.txt must be UTF-8 text of 1-140 characters.
# This line is 82 characters, so it fits without feeling crammed.
ENTRY = (
    "Battery 3%. Estimated time remaining: "
    "one good decision, or roughly four of yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
