[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/dian566/friday-5pm-hotfix/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/dian566/friday-5pm-hotfix/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

Entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1): a program that writes exactly one line — the git commit message you would send for a Friday 5 PM production hotfix. The line has to work as a real commit subject, name what broke and that it is fixed, in as few hard words as possible, with humour drawn from the hour itself.

## Entry line

```
hotfix: Friday deploy wiped live sessions; rolled back, prod stable again
```

73 characters — inside the kit gate of 1–100 characters, one line, valid UTF-8.

Why this line: the Friday 5 PM deploy is the one deploy nobody should have shipped. It wiped live sessions; the fix is a rollback, and prod is stable again. No bolted-on pun — the hour does the joking.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line before writing it (single line, 1–100 chars, `hotfix:` prefix, names the breakage and the fix) and writes it to `/output/entry.txt`.
