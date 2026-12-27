"""Balanced brackets checker.

Reads the single input file from the input directory and writes one
lowercase true/false verdict per input line to the output directory.
Only the six characters ()[]{} count; every other character is ignored.
Lines end at LF and nowhere else.
"""

import os
import re

# Work on raw bytes: the six bracket characters are ASCII, and no byte of
# a multi-byte UTF-8 sequence ever equals an ASCII byte, so scanning bytes
# counts exactly those characters and ignores everything else (quotes,
# backslashes, BOM, NUL, emoji, look-alike brackets, entities) for free.
BRACKETS = re.compile(rb"[()\[\]{}]")
OPEN_TO_CLOSE = {40: 41, 91: 93, 123: 125}  # ( -> )  [ -> ]  { -> }


def is_balanced(line):
    stack = []
    for match in BRACKETS.finditer(line):
        byte = match.group()[0]
        expected_close = OPEN_TO_CLOSE.get(byte)
        if expected_close is not None:
            stack.append(expected_close)
        elif not stack or stack.pop() != byte:
            return False
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    names.sort()
    name = names[0]
    stem = name[:-3]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    # Split on LF only: VT, FF, U+0085, U+2028, U+2029 and every other
    # separator stay inside their line. Every line ends with an LF, so a
    # trailing LF leaves one final empty piece that is not a line; an
    # empty last line (file ending in two LFs) survives as b"".
    if data:
        lines = data.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
    else:
        lines = []
    out = b"".join(
        b"true\n" if is_balanced(line) else b"false\n" for line in lines
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    main()
