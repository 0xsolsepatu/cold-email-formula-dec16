import os

TEXT = """SUBJECT (pick 1):
1. [Company] + [pain in 3 words]?
2. How [peer] fixed [pain]
3. After [trigger], [FirstName]?
4. Quick idea for [team]

EMAIL:
Hi [FirstName] — saw [trigger: launch/hire/funding/post] at [Company]. Right after that, teams usually hit [specific pain], quietly costing [time/money/deals].

We help [similar teams] [outcome] without [tradeoff: headcount/migration/long setup]. [Peer] got [result] in [timeframe]; I'll share the exact playbook, not a pitch.

Open to 12 minutes Thu or Fri? Reply "yes" and I'll send two times. Not relevant? Say so — I'll close the loop.

[Name], [Product]

FOLLOW-UP (Day 3, same thread):
[FirstName], useful either way: [mini-tip/stat tied to pain]. Want the 2-minute version for [Company], or should I close this out?

BREAKUP (Day 10):
Closing the loop — if [pain] matters next quarter, reply "later" and I'll check back then.

Rule: every [bracket] = one real detail, or don't send.
Ex: "Saw Acme's Austin launch — ramp time usually slips."
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
