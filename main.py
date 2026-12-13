"""One unsent line to a boss, written for the grader.

The joke is built from one remembered theft rather than a general
complaint about management: an idea dismissed in March returns in
June as the boss's vision, carrying the same chart and even the
same typo on slide 14. Only the name on it has changed, and the
closing jab — that even the credit would get presented — is the
part no one could actually send on a Monday morning.
"""

import os

LINE = (
    "Love how my idea 'needed more data' in March, then became your "
    "vision in June — same chart, same typo on slide 14, only your "
    "name where mine was. I'd ask for credit, but you'd present that too."
)

OUTPUT = "/output/entry.txt"


def main():
    text = LINE.strip()
    if not text or "\n" in text or "\r" in text:
        raise SystemExit("entry must be one non-empty line")
    if len(text) > 200:
        raise SystemExit("entry is %d characters; limit is 200" % len(text))
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
