#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

Writes exactly one emoji (low battery) to entry.txt: the honest state of
an empty wallet. No words, no punctuation, no trailing newline.
"""

import hashlib
import os
import sys
import unicodedata

# The entry: exactly one emoji. Low battery = the wallet is drained.
# U+1FAAB, a single code point, so "exactly one emoji" is unambiguous.
ENTRY = "\U0001faab"

# Gate limits from the bounty kit: entry.txt must be 1-280 characters.
MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    # Gate validation: non-empty, not whitespace-only, within length limits.
    if not ENTRY:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if ENTRY.strip() == "":
        print("error: entry is whitespace-only", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(
            "error: entry is %d characters, must be %d-%d"
            % (len(ENTRY), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    # Exactly one emoji: a single code point, no combining marks or
    # variation selectors hiding a second character.
    if len(ENTRY) != 1:
        print(
            "error: entry must be exactly one emoji, got %d code points"
            % len(ENTRY),
            file=sys.stderr,
        )
        return 1
    # One code point is not enough on its own: a lone variation selector,
    # combining mark, separator, or control character would pass the
    # length check without being an emoji at all. Reject those categories
    # so the single character is a real standalone symbol.
    category = unicodedata.category(ENTRY)
    if category[0] in ("M", "C", "Z"):
        print(
            "error: entry is not a standalone emoji (category %s)" % category,
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    # Write exactly the emoji, UTF-8, with no trailing newline.
    payload = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as handle:
        handle.write(payload)

    # Read back and verify: byte-identical and same character count.
    with open(entry_path, "rb") as handle:
        read_back = handle.read()
    if read_back != payload:
        print("error: read-back bytes differ from written bytes", file=sys.stderr)
        return 1
    decoded = read_back.decode("utf-8")
    if decoded != ENTRY or len(decoded) != len(ENTRY):
        print("error: read-back text differs from entry", file=sys.stderr)
        return 1

    digest = hashlib.sha256(payload).hexdigest()
    print("entry: %s" % ENTRY)
    print("characters: %d" % len(ENTRY))
    print("bytes: %d" % len(payload))
    print("sha256: %s" % digest)
    print("wrote: %s" % entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
