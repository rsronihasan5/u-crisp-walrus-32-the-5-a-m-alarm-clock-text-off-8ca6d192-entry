#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off -- one-line entry.

Written from scratch for the make.fun bounty of the same name.  The
bounty asks for the text an alarm clock would send at 5 a.m., so the
whole entry is that one text and this program exists only to write
it out deterministically.

How the line was chosen
-----------------------
Ten candidate texts were drafted from the alarm clock's point of
view, then strict-judged on three axes, in this order:

1. Humor -- does it get a laugh from someone who is barely awake?
2. Originality -- is the mechanism fresh, or the usual snooze-button
   and "rise and shine" material every alarm joke reaches for?
3. Voice -- does it actually read like a text received at 5 a.m.:
   short, blunt, a little smug, no wasted words?

Scoring summary (humor / originality / voice, out of 10): the
winner scored 9 / 9 / 9.  Its mechanism is a conspiracy: the bed is
lying to you, the blanket is its accomplice, and the clock -- the
one character everyone hates at 5 a.m. -- casts itself as "the only
honest one here".  That gives the clock a personality in a single
beat, and the flat opener "Hey. It's 5." is exactly how a smug text
starts.  The closest runners-up scored lower on originality: the
snooze-button truce ("you're not to be trusted", 8 / 6 / 8) and the
easy-way/beeping-way ultimatum (8 / 6 / 9) are both funny, but both
are built from familiar alarm-clock beats; the bed-and-blanket
conspiracy is not.

Output contract
---------------
Writes ``entry.txt`` into ``$MAKEFUN_OUTPUT_DIR`` (default
``/output``), containing exactly the chosen text and nothing else:
no trailing newline, no title, no commentary.  The line is 103
characters, inside the 140-character gate, and repeated runs are
byte-identical because the text is a constant and no clock, random
source, or environment value leaks into the output -- which is
fitting, since the one clock in this entry always says the same
thing at 5.

Standard library only.
"""

import os
from pathlib import Path

# The chosen text, kept verbatim.  Do not "improve" the wording
# here: the flat opener, the lying bed, the accomplice blanket, and
# the clock's claim to be the only honest one are the joke, and
# every candidate comparison in CANDIDATES.md was judged against
# this exact text.
TEXT = (
    "Hey. It's 5. Your bed is lying to you, your blanket is an "
    "accomplice, and I'm the only honest one here."
)

# Bounty gate: a single line of at most 140 characters.
MAX_CHARS = 140

# The beats the strict judging rewarded, named so a future editor
# can see what must survive any rewrite: the blunt 5 a.m. opener,
# the conspiracy (lying bed, accomplice blanket), and the clock's
# smug claim to honesty.
REQUIRED_BEATS = ("It's 5", "bed is lying", "accomplice", "only honest one")

# Strict-judging record for the top of the field, kept in code (not
# just in CANDIDATES.md) so the choice stays auditable: each entry is
# (label, humor, originality, voice).  The winner must remain the
# outright leader on total score; if a future edit ever changes
# TEXT, this table is the evidence it has to beat, and the revision
# note in CANDIDATES.md explains why the conspiracy won.
CANDIDATE_SCORES = (
    ("winner: bed lying, blanket accomplice, clock honest", 9, 9, 9),
    ("runner-up: easy way or the beeping way", 8, 6, 9),
    ("runner-up: snooze button agrees you can't be trusted", 8, 6, 8),
    ("future self sent me, sorry about the screaming", 7, 7, 8),
    ("prize is consciousness, no returns", 7, 6, 7),
)


def check_winner_still_leads() -> None:
    """Guard the judging record: the winner must lead on total.

    This is a consistency check on the documented decision, not on
    the output text.  It fails loudly if the score table is edited
    into a state where the submitted text is no longer the
    strict-judged strongest candidate.
    """
    totals = [humor + originality + voice
              for _label, humor, originality, voice in CANDIDATE_SCORES]
    if totals[0] != max(totals) or totals.count(totals[0]) != 1:
        raise ValueError("winner no longer leads the candidate scores")


def validate(text: str) -> str:
    """Return ``text`` unchanged if it satisfies the bounty gate.

    The checks mirror the kit rules for a one-line text entry:
    exactly one line, non-empty, no leading or trailing whitespace
    (which would waste characters and look sloppy in a feed), and
    within the 140-character limit.  A failure raises ``ValueError``
    rather than silently writing a disqualified entry.
    """
    if not text:
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} gate"
        )
    for beat in REQUIRED_BEATS:
        if beat not in text:
            raise ValueError(f"entry lost a required beat: {beat!r}")
    return text


def output_dir() -> Path:
    """Resolve the output directory, creating it if needed.

    ``MAKEFUN_OUTPUT_DIR`` is honoured when set and non-empty; the
    fallback is ``/output``, where the bounty runner collects the
    entry.  The directory is only ever created, never removed, so
    re-running the program is always safe.
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main() -> None:
    """Validate the text and write it as ``entry.txt`` (UTF-8).

    Revision note: the judging guard runs before anything is
    written, so a broken score table can never produce a fresh
    entry file that disagrees with CANDIDATES.md.  The written
    bytes are unchanged from the first version -- exactly the
    103-character text, no trailing newline.
    """
    check_winner_still_leads()
    text = validate(TEXT)
    (output_dir() / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
