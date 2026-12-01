"""One-line deadline-excuse entry writer.

Writes one fixed excuse to ``entry.txt`` in the output directory given by
``MAKEFUN_OUTPUT_DIR`` (``/output`` when unset). Pure standard library:
no network, no randomness, and no reading the clock.
"""

import os

ENTRY = 'The deadline moved itself — I have the calendar invite to prove it, and the calendar is not taking questions.'


def main() -> None:
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    path = os.path.join(dest_dir, "entry.txt")
    tmp_path = path + ".tmp-" + str(os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Read the file back and check it: proper UTF-8, non-empty, and no
    # longer than the 120-character cap the competition sets.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    if text != ENTRY:
        raise SystemExit("entry.txt read-back mismatch")
    if not 1 <= len(text) <= 120:
        raise SystemExit("entry.txt length out of range")


if __name__ == "__main__":
    main()
