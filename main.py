"""I Resigned, I Didn't Break: one-sentence umbrella excuse for make.fun.

Revision note: the first draft ended with "a bus-stop puddle as my office";
revised to the sideways-gust performance review so the workplace premise
lands the punchline in the same breath as the storm detail.
"""

import os

# Gate: one sentence, 172 characters, written to /output/entry.txt.
ENTRY = (
    "I didn't break, I resigned: you only ever opened me for drizzle, "
    "then promoted me to storm duty with no training, no raise, and a "
    "sideways gust doing my performance review."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
