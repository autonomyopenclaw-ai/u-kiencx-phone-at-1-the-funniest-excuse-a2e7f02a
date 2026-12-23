"""Phone at 1%: The Funniest Excuse.

Writes one funny line in English — the phone's funniest excuse for
dying at 1% battery — to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
"""

import os

EXCUSE = (
    "Tell my charger it was always you. I just couldn't commit to one outlet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
