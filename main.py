"""Balanced brackets checker for make.fun.

Reads the single ``<id>.in`` file in the input directory and writes
``<id>.out`` in the output directory: one ``true``/``false`` line per
input line, saying whether that line's brackets are balanced.

Only the six ASCII brackets ( ) [ ] { } count; every other character
is ignored wherever it stands.  A line ends at an LF and nowhere else,
so vertical tabs, form feeds, U+0085, U+2028, U+2029, a byte-order
mark and NUL characters are all just part of their line.

The work is done on raw bytes.  That is safe here: the brackets and LF
are ASCII, and UTF-8 multibyte sequences never contain bytes below
0x80, so no byte of a multibyte character can be mistaken for a
bracket or a line ending.  It also means no decoding step can choke
on, strip, or normalise anything (a BOM or NUL is simply a byte that
is not a bracket).
"""

import os

# Every byte except the six brackets and LF.  Deleting these with
# bytes.translate (done in C) leaves exactly the bytes that can affect
# the answer, so the Python-level loop below only ever sees brackets
# and line endings -- a 1,000,000-byte line of prose costs no loop at
# all.  LF is kept, so the line count is preserved exactly.
IGNORED_BYTES = bytes(byte for byte in range(256)
                      if byte not in b"()[]{}\n")

# For a closing bracket, the opening bracket it must match; 0 for any
# other byte.  Indexed by byte value.
MATCHING_OPENER = [0] * 256
for _closer, _opener in ((b")", b"("), (b"]", b"["), (b"}", b"{")):
    MATCHING_OPENER[_closer[0]] = _opener[0]
del _closer, _opener

TRUE = b"true\n"
FALSE = b"false\n"


def line_is_balanced(brackets):
    """True iff one line's brackets (bytes, brackets only) nest properly.

    An explicit bytearray is the stack of open brackets, so nesting
    depth is limited only by memory, never by the recursion limit.
    """
    if len(brackets) % 2:
        return False  # brackets come in pairs
    stack = bytearray()
    matching_opener = MATCHING_OPENER
    for byte in brackets:
        opener = matching_opener[byte]
        if opener:
            if not stack or stack[-1] != opener:
                return False
            stack.pop()
        else:
            stack.append(byte)
    return not stack


def solve(data):
    """Return the output bytes for the whole input file's bytes.

    Lines are separated by single LFs with one trailing LF at the end
    of the file, so splitting on LF and dropping the empty piece after
    that final LF gives exactly the lines -- including an empty first
    or last line (a file ending in two LFs has an empty last line, and
    a file of only LFs is all empty lines).  Nothing is stripped or
    trimmed.  An empty file holds no line at all, so it gets an empty
    answer; a final line without its LF (which the brief rules out)
    is still answered rather than dropped.
    """
    if not data:
        return b""
    # Drop every ignored byte; what remains is brackets and LFs, with
    # the same lines in the same order.
    lines = data.translate(None, IGNORED_BYTES).split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()  # the piece after the final LF is not a line
    return b"".join(TRUE if line_is_balanced(line) else FALSE
                    for line in lines)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")]
    # The brief promises exactly one file, named <id>.in.  Fall back to
    # the only file present if it somehow lacks the suffix.
    input_name = inputs[0] if inputs else names[0]
    stem = input_name[:-3] if input_name.endswith(".in") else input_name

    with open(os.path.join(input_dir, input_name), "rb") as handle:
        data = handle.read()

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
