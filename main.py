"""The Comment Above the Code (make.fun bounty
u-mfnakmal-the-comment-above-the-code-35e38026).

Writes one line to /output/entry.txt: the comment a developer left above
fragile production code, funny because it is true. The line is judged
head-to-head by an AI judge on subject, stinging honesty, economy,
freshness and sounding like a real comment left in a codebase, so it
must name a recognisable failure, land its punchline on the last few
words, and read like something actually written above scary code.

Candidates considered (all under the 200 character gate):

1. "It works, nobody knows why, and the last person who understood it
   left in 2019." (79 chars) On subject and true, but "nobody knows
   why" plus the departed expert is a well-worn trope; weak on
   freshness.
2. "Do not refactor. Do not rename. Do not even look at it too long."
   (64 chars) Economical and in a real developer's voice, but it is
   only a warning: it names no concrete failure, so the sting is mild.
3. "This function has survived three rewrites, two outages, and one
   developer who swore he understood it." (101 chars) Specific and
   funny, with the punchline landing at the end, but a little long
   and the "survivor" framing is familiar.
4. "If you change line 47, the invoice printer in Ohio stops working.
   We don't know why either." (91 chars) WINNER. Names a concrete,
   recognisable failure: changing one line breaks an unrelated system
   in another state, the classic legacy coupling horror. The punchline
   ("We don't know why either") lands on the last words, the angle is
   fresh (nobody else submits an Ohio invoice printer), and it reads
   verbatim like a real comment left above code nobody dares touch.
5. "Written in 2014, patched in 2016, prayed over ever since."
   (57 chars) Very economical and punchy, but it is more caption than
   comment: it names no failure, only a timeline.
6. "The tests pass because the tests were written by the same person
   who wrote this. Do not trust either." (101 chars) A fresh angle
   with a real sting (circular test trust), and the punchline lands
   at the end, but the setup is long and "Do not trust either" reads
   slightly lecture-like rather than like a comment.
7. "Touch this and the 2 a.m. pager goes off. I know because I
   touched it once." (75 chars) Real voice and personal, but the
   "I touched it once" confession is a familiar trope and the failure
   it names (a pager) is thinner than a named coupling.
8. "Yes, it is a 400-line if-else. No, we cannot explain the else.
   Leave it alone." (78 chars) Names a real failure (the unexplained
   else branch) and is economical, but the ending "Leave it alone"
   lands flat after a stronger middle.

Why the winner wins, against the judge's own criteria:
- On subject: it is a warning above fragile legacy code, about the
  code itself, not about programmers in general.
- Honesty stings: it names spooky action at a distance, one line
  breaking a printer in another state, a failure every developer
  who has worked on legacy code recognises instantly.
- Economical: two short sentences, every word earning its place,
  and the turn lands on the last five words.
- Fresh: no off-by-one, no "who wrote this", no "no comments";
  the Ohio invoice printer is an angle nobody else will have.
- Reads like a real comment: a working developer warning the next
  person off a line number, in plain language, with no contest
  caption energy.

Gate: the entry must be UTF-8 text of 1 to 200 characters, not only
white space. The winning line is 91 characters, comfortably inside.
"""

import os

MAX_ENTRY_CHARS = 200

WINNING_LINE = "If you change line 47, the invoice printer in Ohio stops working. We don't know why either."


def validate_line(line: str) -> None:
    """Check the line against the competition gate before writing.

    The gate demands one single line of text, so a newline inside the
    line is rejected here instead of silently producing a multi-line
    entry.
    """
    if not line.strip():
        raise ValueError("entry line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError(
            "entry line must be a single line: it contains a newline "
            "character, but the gate requires one line of text"
        )
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_ENTRY_CHARS} character gate"
        )


def write_entry(output_dir: str) -> str:
    """Write the winning line to entry.txt in output_dir, return its path."""
    validate_line(WINNING_LINE)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WINNING_LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(output_dir)
    print(f"Wrote {len(WINNING_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
