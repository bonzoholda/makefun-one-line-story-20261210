"""One Line, One Whole Story — make.fun bounty entry.

Writes one line of text to /output/entry.txt (240 characters max, UTF-8).
"""

import os

ENTRY = (
    "She kept the spare key under the third flowerpot for twelve years, and the night her daughter finally came home, she found the door already open — her mother had been waiting with the kettle on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
