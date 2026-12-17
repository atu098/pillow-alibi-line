#!/usr/bin/env python3
# The Pillow's Alibi: One Funny Line -- the pillow pleads its case.
#
# Draft notes for this particular line:
# - The title promises an alibi, so the pillow should sound like a
#   defendant, not a narrator. Opening with "Your Honor" puts it on
#   the witness stand in two words and frames everything after as
#   testimony rather than a generic excuse about being comfy.
# - A pillow's evidence has to be things only a pillow would know:
#   the snoozed alarm felt through the mattress, and above all the
#   flip to the cool side, which every sleeper recognises as the
#   exact moment going back to sleep becomes a deliberate decision.
# - The defence works by reassigning blame with a straight face.
#   The owner gave two contradictory orders -- the alarm said get
#   up, the flip said stay -- and the pillow claims it simply
#   followed the one issued by a conscious person.
# - "While conscious" is the turn: it quietly argues the alarm was
#   set by a stranger (last night's optimistic self) while the
#   flip was a real-time instruction from the man himself.
# - Keeping the owner as "he" and the pillow as "I" makes the
#   voice unmistakable in one read, and the courtroom register
#   against such a small domestic crime is where the laugh sits.
# - No mention of softness, feathers or dreams: those are the
#   obvious pillow jokes, and this pillow is too busy lawyering.
# - Revision pass: an earlier draft ended "I just did my job",
#   which was true of any pillow and wasted the flip. The final
#   wording treats the flip as a signed order, so the cool side
#   becomes evidence for the defence instead of set dressing.
# - "Twice" matters too: one snooze is an accident, two is a
#   pattern, and a defendant building a case would count them.

import os
import sys

LINE = (
    "Your Honor, he snoozed the alarm twice, then flipped me to "
    "the cool side. I didn't keep him asleep; I obeyed the only "
    "order he gave while conscious."
)


def main() -> int:
    # Gate self-check, mirroring the sealed scorer exactly: the
    # output must be UTF-8 text of 1 to 160 characters and not
    # only white space, or the entry is invalid before judging.
    # One physical line as well, because the brief asks for a
    # single funny line spoken by the pillow in its own defence.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    LINE.encode("utf-8")  # raises here if it were not valid UTF-8

    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets a
    # local run write somewhere harmless instead of the real path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
