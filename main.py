"""Delete Prod, Say Please — a make.fun one-line entry.

Writes exactly one line of text to /output/entry.txt:
the politest apology after deleting the production database.
Stdlib only, deterministic, no network.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "I'm so sorry \u2014 I deleted the production database. I've put the kettle on, and I'll happily retype it all from memory."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
