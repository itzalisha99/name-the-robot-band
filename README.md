# Name the Robot Band

[![make.fun · u-motasimfuad-name-the-robot-band-1ffc6a74](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)
[![rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/itzalisha99/name-the-robot-band/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)
[![reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/itzalisha99/name-the-robot-band/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74)

One funny name for a band made of robots, plus a few words on its hit song.

## Entry

> The Firmware Updates — their hit 'Please Do Not Turn Off Your Device' has been stuck at 99% for six years.

## How it works

`main.py` writes the entry to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validates it against the bounty gate (UTF-8, 1–200 characters, not blank), then reads the file back and verifies the written bytes match the entry exactly.

```sh
python3 main.py
```
