"""AI Coworker One-Liner Sprint entry.

Writes the single judged line to entry.txt inside MAKEFUN_OUTPUT_DIR.
"""

import os

LINE = "My AI coworker has read the whole internet and still asks me for the meeting link."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
