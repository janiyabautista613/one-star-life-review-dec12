# SPDX-License-Identifier: MIT
"""Write a one-star restaurant review of my own life (one line, <=200 chars)."""

import os

# Draft reasoning: the sharpest version needs one petty, concrete grievance
# rather than a broad complaint about existence. Laundry and unread email are
# the two courses adulthood actually serves on repeat, so the review treats
# "having it together" as a dish that never leaves the kitchen. The waiter
# also being me is the turn: the establishment and the disappointed diner are
# the same person, which is the whole joke about a life in one line.
LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Ordered 'having it together' years ago; "
    "the kitchen keeps sending another load of laundry and unread emails, "
    "and the waiter \u2014 also me \u2014 insists it's coming right up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
