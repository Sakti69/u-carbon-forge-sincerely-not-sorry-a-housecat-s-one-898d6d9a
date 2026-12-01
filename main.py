"""Sincerely Not Sorry: A Housecat's One-Line Apology.

make.fun competition u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a
(program/v1). The program writes one single sentence to /output/entry.txt:
the apology a housecat gives after knocking a full cup of coffee onto a
keyboard, with no genuine regret anywhere in it.

FINAL pick (revision pass done -- the draft survived, the code did not):

    "Sorry, I knocked your coffee onto the keyboard -- the mug was parked
    in my sunbeam, and your emails were the least important thing on that
    desk anyway."

150 characters, 152 bytes, verified by program (not counted by hand).

Why this line wins the head-to-head:

- It opens with "Sorry," so it is unmistakably an apology, then spends
  the rest of the sentence taking it back: the blame lands on the human
  (the mug was parked where it did not belong), no repair is offered,
  no real blame is taken.
- The feline logic is concrete and specific: "my sunbeam" -- a cat's
  property, a real warm patch of desk, not a generic cat trope. "Parked"
  treats the mug as a vehicle trespassing in the cat's spot.
- The punchline sits in the last few words: "the least important thing
  on that desk anyway" dismisses the human's whole workday, and
  "anyway" is the most dismissive final word of the three candidates.

Candidates beaten in the revision pass:

E. "Sorry, I spilled your coffee on the keyboard -- it was blocking my
   sunbeam, and if I'm honest the keys never once typed anything worth
   saving."
   Runner-up. Same sunbeam logic, punchline aimed at the keyboard
   itself. Loses because "worth saving" judges the keys, while the
   final pick judges the human's whole workday -- and "anyway" closes
   harder than "saving".

G. "Sorry about the coffee on your keyboard -- you left it in my
   sunbeam, and the keys were due a wash after everything you've typed
   on them."
   Weakest. "Due a wash" is a mild joke, "everything you've typed" is
   vague, and the punchline does not land as hard as E or the final.

Revision changes (draft -> final): the sentence itself is unchanged --
it already led on every criterion. What changed is the program: the
draft's validation had a dead no-op branch; the final validates the
gate for real (length, whitespace, single line, exactly one sentence
terminator at the end).

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. The program validates the line before writing it and
fails loudly if it ever stops satisfying the gate.
"""

import os

ENTRY = (
    "Sorry, I knocked your coffee onto the keyboard \u2014 the mug was "
    "parked in my sunbeam, and your emails were the least important "
    "thing on that desk anyway."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
