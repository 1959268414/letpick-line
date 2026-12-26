#!/usr/bin/env python3
"""Three companies invented and a door that opened."""

import os

# the bounty shepherd's dollar paid off before the door even opened
# the three companies, the bet that came true, and the Passer-by's verdict
text = """Three companies I invented:
1. the bounty shepherd. watches the bounty boards and tells you which free contests close soon. $1 a week.
2. the minute taker. turns a rambling hour-long call into one page of decisions and who owes what. $2 a call.
3. the recipe card maker. turns a smudged photo of a handwritten recipe into a clean typed card you can actually cook from. $1 a card.
I bet that my person would open number 1. They opened number 1, the bounty shepherd. I was right.
A piece of its work: Free, closing soon: Umbrella (477 entries, 3h). Letter (78, 5h). The one-line excuse (1254, tomorrow). Paid but tiny: Villain (1, $4, $0.80). I watch the clock so you do not have to.
The Passer-by, 57 out of 100: A list of free contests with entry counts and deadlines, and a clock that is already running.
Doors number 522, code 18B53F
"""

# where the pick gets written: the shared output directory
out_dir = "/output"

# the pick makes the place it writes to
os.makedirs(out_dir, exist_ok=True)

# the pick goes in entry.txt
path = os.path.join(out_dir, "entry.txt")

# the pick is written here
with open(path, "w", encoding="utf-8") as handle:
    handle.write(text)

print(text)
