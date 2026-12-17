#!/usr/bin/env python3
"""Cat's Out-of-Office: write one auto-reply line to /output/entry.txt.

The brief, in short: the out-of-office auto-reply a cat sets up while its
owner is on vacation. Judged pairwise on fit, funniness, sounding like a
cat, punch, and freshness -- so the writing below works through a draft
pool before settling, the way a comedy writer would in a notebook.

Draft pool (each with the note that killed or kept it):

1. "Purr-lease leave a message, my human is on vacation and I'm catnapping."
   -- Killed: pun-first, and purr/catnap is the stock move every entry makes.

2. "My human is away. I have sat on the keyboard and my official response
   is qqqqqqqqqw111111111."
   -- Funny image, but keyboard-sitting is well-worn cat territory and the
      joke is over before the line is.

3. "Thank you for your email. My human is on vacation and left a sitter,
   whom I have trained to open cans but not yet to grasp that a half-full
   bowl is an emergency."
   -- Good cat priorities, but it reads like a complaint, not an auto-reply,
      and the punch arrives too late.

4. "Out of office: my calendar is full -- fourteen hours of sleep, two
   hours judging the neighbour's dog through glass, and one 3 a.m. sprint
   across the empty bed."
   -- Specific and feline, but it is the cat's own diary rather than a
      reply covering for the absent human.

5. "Auto-reply: my human is on vacation, so I'm acting manager. I've
   approved an extra breakfast, fired the vacuum, and scheduled all
   replies for 3 a.m., when I do my loudest work."
   -- Kept. It opens as a real auto-reply, then escalates in three beats,
      each one a cat priority dressed in office language: food policy,
      sacking a feared appliance, and the 3 a.m. yowl reframed as a work
      schedule. "Acting manager" gives the cat its self-importance, and
      "my loudest work" lands the joke without spelling out the screaming.

Revision pass: re-read draft 5 against the gate and the brief. It is the
only draft that is unmistakably an auto-reply (it opens "Auto-reply:" and
covers for the absent human), and each clause is a policy a cat would
actually enact, so the line stays verbatim. What the revision adds is a
guard: the length check below fails loudly in local testing if a future
edit ever pushes the line outside the 1-200 character gate, instead of
letting the scorer be the first to notice.
"""

import os

# The chosen line (draft 5 above). One line, well inside the 1-200
# character gate.
ENTRY = (
    "Auto-reply: my human is on vacation, so I'm acting manager. "
    "I've approved an extra breakfast, fired the vacuum, and scheduled "
    "all replies for 3 a.m., when I do my loudest work."
)


assert 1 <= len(ENTRY) <= 200, "entry line outside the 1-200 character gate"


def main() -> None:
    # ENTRY_OUTPUT lets the line be tested locally; the grader runs with
    # no override, so the default /output/entry.txt is what counts there.
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)

    # Write in place: never remove the output directory or file first --
    # the scorer may have created them under a different owner, and
    # deleting would fail where overwriting succeeds.
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Make sure the scorer can read the file. Best effort only: if the
    # file belongs to another user this raises, and that must not turn a
    # successfully written entry into a crashed run.
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
