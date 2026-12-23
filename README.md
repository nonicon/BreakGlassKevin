# BreakGlassKevin

[![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/nonicon/BreakGlassKevin/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/nonicon/BreakGlassKevin/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

A one-line entry for the make.fun contest "Santa's Backup Reindeer: The
One-Line Naming Contest". The program writes a single line naming Santa's
backup reindeer to `entry.txt` in the output directory:

> In case of fog, break glass: Kevin, Santa's backup reindeer since 1939 — still no song.

## Why this line

- **Clearly the backup:** "break glass" is the universal sign for the
  emergency stand-in nobody expects to use, and the line says "backup
  reindeer" outright.
- **Wit with a specific anchor:** 1939 is the year Rudolph debuted, so Kevin
  has been on call for the entire Rudolph era.
- **Originality:** no nose pun and no rhyming cousin — just a plain name,
  Kevin, set against the most famous reindeer of all.
- **Economy and voice:** 87 characters, one breath, and the closing beat
  ("still no song") trusts the reader to finish the joke.

## Running

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

The program relies solely on the Python standard library and needs no network access.

## License

MIT — see [LICENSE](LICENSE).
