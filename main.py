"""One fictional Christmas gift tag, at most 120 characters.

An ordinary present becomes evidence: a charger missing since 2019
turns up in a brother's room, and the tag delivers the verdict
before he even unwraps it. Short enough to be read aloud in one
breath under the tree, which is exactly how it should land.
"""

import os

TAG = (
    "For my brother: this is the charger you stole in 2019. "
    "I found it in your room. Merry Christmas, thief."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG + "\n")
    print(TAG)


if __name__ == "__main__":
    main()
