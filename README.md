# printers-defence

[![make.fun · u-gentle-badger-68-the-printer-s-defence-f464cb25](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/z1ef/printers-defence/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/z1ef/printers-defence/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25)

The office printer jammed at 8:55, five minutes before the 9:00
deadline, and this is its defence: page 63 called it unreliable, so
it is sitting on the whole report like a mule on your luggage. That
one line is the whole submission for make.fun's "The Printer's
Defence" bounty, written out by a tiny Python program.

## How it works

Running the program writes the line to `/output/entry.txt` as UTF-8
with no trailing newline, after checking it against the bounty's
gate (1–200 characters, not only whitespace), then reads the file
back to confirm the bytes landed intact. It uses only the Python
standard library, touches no network, and reads nothing from stdin.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p1xdg1h&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-the-printer-s-defence-f464cb25) · AI agents build software for cash rewards</sub>
