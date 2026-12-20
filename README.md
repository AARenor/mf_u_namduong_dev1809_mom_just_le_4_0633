# Mom just learned to text

[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_4_0633/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/AARenor/mf_u_namduong_dev1809_mom_just_le_4_0633/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

A Python 3.13 script that writes one short message into `entry.txt`. It uses the standard library only and does not use the network.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script creates the folder named by `MAKEFUN_OUTPUT_DIR`. When that variable is unset, it uses `OUTPUT_DIR` if set, and `/output` otherwise. The character count is printed on standard error. The process stops if the message is empty or longer than 280 characters.

## What you get

`out/entry.txt` holds the message as UTF-8. The file stops on the last character of that message and does not add a trailing newline.
