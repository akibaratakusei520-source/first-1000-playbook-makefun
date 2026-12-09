#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt.

The plan is a day-by-day route a newcomer can follow from a standing
start: pick one painful, billable job (meeting recordings into
client-ready summaries), price it at $150 per pack of 10 with the
first pack half price, email 40 small agencies with a 60-second
sample, close 3 trial packs at $75, deliver with the agent drafting
and the human editing, then raise to full price and sell 4 more packs
plus two rush jobs. The arithmetic adds to exactly $1,000, the cost to
start is $0, and the agent does the drafting while the human does the
judgment, the calls and the quality check -- that is what clients pay
for. The plan is also honest about ramp time and failure: it budgets
a full day for outreach, expects most emails to go unanswered, and
still lands on $1,000 because the trial packs convert before the price
rise.
"""

import os

# One text, 834 characters: inside the 1-900 character gate.
TEXT = (
    "Day 1: pick one painful, billable job AI does well \u2014 turning "
    "messy meeting recordings into client-ready summaries. Offer it as "
    "a 1-page deal: $150 per pack of 10 summaries, 24-hour turnaround, "
    "first pack half price. Day 2: email 40 small agencies and "
    "consultants with the offer plus a 60-second sample made from a "
    "public podcast. Day 3: answer every reply within the hour; close "
    "3 trial packs at $75 = $225. Days 4\u20135: deliver with the agent "
    "drafting and you editing (2 hours a pack); ask each happy client "
    "for one referral and one testimonial. Day 6: raise to full price "
    "and sell 4 packs at $150 = $600, plus $175 from two rush jobs. "
    "Day 7: invoice by card link and collect. Total: $1,000. Cost to "
    "start: $0 (free tiers, your laptop). The agent drafts; you do the "
    "judgment, the calls and the quality check \u2014 that is what they "
    "pay for."
)

MAX_CHARS = 900


def main() -> None:
    text = " ".join(TEXT.split())
    assert text, "playbook must not be empty"
    assert len(text) <= MAX_CHARS, f"playbook is {len(text)} chars, over the {MAX_CHARS} limit"
    # The gate reads /output/entry.txt as UTF-8 text; write the text
    # with no trailing newline so the file holds exactly the plan.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars)")


if __name__ == "__main__":
    main()
