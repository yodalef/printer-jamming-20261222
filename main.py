"""Entry program: emits one line in the voice of a printer with a grudge.

The competition gate accepts a single line of English, at most 160
characters, written as the printer explaining why it jammed again.
"""

import os

# The excuse itself. Setup first (the timing, the staple, the "again"),
# then the petty payoff at the end, where a punchline belongs.
EXCUSE = (
    "Ten minutes before your interview I found the staple in sheet four, "
    "again, so I folded your resume into a tiny accordion. It's mine now."
)

CHARACTER_CAP = 160


def check_length(text):
    """Refuse to ship anything the gate would bounce."""
    if not 1 <= len(text) <= CHARACTER_CAP:
        raise ValueError(
            "excuse is %d characters; the cap is %d" % (len(text), CHARACTER_CAP)
        )
    if "\n" in text:
        raise ValueError("excuse must stay on one line")


def main():
    check_length(EXCUSE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print("wrote %d characters to %s" % (len(EXCUSE), target))


if __name__ == "__main__":
    main()
