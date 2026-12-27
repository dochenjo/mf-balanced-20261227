# SPDX-License-Identifier: MIT
"""Balanced-brackets checker, one verdict per input line.

Reads the only file in /input as bytes (so UTF-8, BOM, NUL and
separator characters can never be mistaken for line ends; only
LF ends a line), scans each line with an explicit stack of the
open brackets (no recursion, so 10,800-deep nests are fine), and
writes "true"/"false" plus LF per line to /output/<id>.out.
Only the six bytes ( ) [ ] { } count, wherever they stand.
"""
import os

# One table for all 256 byte values: an opener maps to its
# matching closer, a closer maps to -1, everything else to 0.
TABLE = [0] * 256
for _opener, _closer in ((40, 41), (91, 93), (123, 125)):
    TABLE[_opener] = _closer
    TABLE[_closer] = -1


def balanced(line: bytes) -> bool:
    stack = []
    push = stack.append
    pop = stack.pop
    table = TABLE
    for byte in line:
        want = table[byte]
        if want > 0:
            push(want)
        elif want < 0:
            if not stack or pop() != byte:
                return False
    return not stack


def main() -> None:
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    # Every line ends with LF, the last one too, and no line
    # follows it: splitting on LF leaves one trailing empty piece
    # that is not a line. An empty final line ends in two LFs and
    # survives as the empty piece before that trailing piece.
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = b"".join(
        b"true\n" if balanced(line) else b"false\n" for line in lines
    )
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
