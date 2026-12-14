"""Write the one-line oversleeping excuse to /output/entry.txt.

Candidates weighed against the judge's brief (works as an excuse first,
then a fresh comic turn, lands in one reading, concrete detail, tight
wording):
  - My alarm went off at 7, but my cat sat on it and filed it under
    'purring, do not disturb.'
  - I set five alarms; they unionized and negotiated a snooze.
  - I dreamed I was already at work, so waking up felt like unpaid
    overtime.
  - My phone updated overnight and moved my alarm to a timezone where
    I'm still yesterday.
  - I was awake at six -- my bed just hadn't released me from the
    free trial.
  - The rooster next door called in sick, and nobody told the backup
    rooster.
  - I hit snooze in my dream and it worked in real life. Technology
    is terrifying.
  - My alarm played my favorite song, so I let it finish -- then the
    album, then the encore.
  - I trained for a marathon in my sleep and my legs demanded a
    recovery day.
  - Daylight saving took an hour; I was just collecting interest.
  - At 6:40 I dreamed I was already at work; waking up felt like
    unpaid overtime, so I clocked back into sleep.
  - My 6 a.m. alarm woke me, but I dreamed I'd already answered it,
    so I slept through the sequel.
  - Chosen below: two clock times carry the setup, and the blame
    lands on dream-me for abandoning real-me -- a fresh turn that
    reads in one pass.
"""

import os

LINE = (
    "I set a 6 a.m. alarm, dreamed I got up, and woke at 9 furious "
    "at dream-me for leaving real-me in bed."
)


assert 1 <= len(LINE) <= 120, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
