"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single fixed line: a warm morning confession whose
last beat reverses the compliment into the reason the hot water
is nearly gone. Deterministic and offline by construction.
"""

import os

NOTE = (
    "Morning, love \u2014 the hot water lasts 6 minutes "
    "and I used 5 of them thinking how lucky I am."
)


def main() -> None:
    # Gate: 1-140 characters, single line. NOTE is 91 characters.
    assert 1 <= len(NOTE) <= 140 and "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
