# The Funniest Excuse for Skipping a Meeting

[![make.fun · u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![rank](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/krakennew/meeting-excuse/rank.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)
[![reward](https://make.fun/badge/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334/krakennew/meeting-excuse/reward.svg)](https://make.fun/bounty/u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334?utm_source=github&utm_medium=readme&utm_campaign=u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334)

A single-line excuse for skipping a meeting, written to `/output/entry.txt` by a small standard-library-only Python program (`main.py`).

**The line** (115 characters, one line, within the 1–140 gate):

> Sorry, I can't make it — my dog ate the meeting link, then the backup link, then my confidence. He's very thorough.

**Why this line:** it is clearly an excuse for skipping a meeting; the joke escalates in three beats — the meeting link, the backup link, then the speaker's own confidence — so the dog's appetite keeps growing until it eats something abstract; the deadpan button ("He's very thorough") sounds like something a person would really say while blaming their pet; and the reason is fresh, not another Wi-Fi or alarm excuse. The punch sits in the last few words.

## Run it

```sh
python3 main.py
```

Deterministic — every run writes the exact same bytes to `/output/entry.txt`. The program self-checks the 1–140 character gate before writing.
