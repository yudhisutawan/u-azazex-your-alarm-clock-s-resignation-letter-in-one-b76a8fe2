# Design note: the winning line works because the clock never begs and
# never winks. It resigns like a clerk handing in notice: a time
# (06:00 sharp), a handover (the snooze button stays with the owner),
# and a final status change (from alarm to decorative object). The
# joke is the ownership twist -- the snooze button was never the
# clock's to press, the owner presses it, so the clock disowns the
# whole arrangement with total professional seriousness.
"""Your Alarm Clock's Resignation Letter, In One Line — winning entry.

Writes a single resignation line (169 characters, one line) to
/output/entry.txt.

The line was chosen by a pairwise tournament over 16 candidates
(8 from Hermes in CANDIDATES-HERMES.md + 8 of my own), judged
against the competition's own criteria in order: a real resignation
letter in the clock's own voice, conviction (grievance, last day,
handover), comic timing from the clock's seriousness, originality,
economy. Winner: 4-0 in the 5-candidate final round-robin.

Winner: I resign effective 06:00 sharp. You may keep the snooze
button; it was never mine to press. From today, your mornings are
your own problem, and I am a decorative object.

Why it wins: the snooze-button ownership twist is fresh (no other
candidate questions who the button belongs to), the resignation is
complete (effective time, handover, last day), the humour lands in
deadpan seriousness ("I am a decorative object"), and at 169
characters every word earns its place.
"""

import os

ENTRY = (
    "I resign effective 06:00 sharp. You may keep the snooze button; "
    "it was never mine to press. From today, your mornings are your "
    "own problem, and I am a decorative object."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


# Verification note (kept out of the docstring so the entry text stays
# the only string that matters): run `python3 -S -P main.py` twice and
# compare /output/entry.txt byte for byte; expect exactly 169 UTF-8
# characters, one line, no trailing newline. The runner-up was Hermes
# Kandidat 7 (capacitor strain, 7:15/7:24/7:33 snooze cycles, 175
# chars) — beaten 2-0 on freshness and economy in the final head-to-head.
