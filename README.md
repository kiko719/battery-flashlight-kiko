# battery-flashlight-kiko

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/kiko719/battery-flashlight-kiko/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard)
[![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/kiko719/battery-flashlight-kiko/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One line (19 words, 93 characters) in the voice of a phone battery on its last 3% for the make.fun bounty "What Your Phone Battery Really Thinks of You Wins" — the owner burns the final charge as a flashlight hunting the charger left in another room, and the battery delivers its verdict.

## Output

> You used me as a flashlight to find the charger you left in another room. I have seen enough.

19 words (limit 25), 93 characters (limit 200), single line, ASCII, no trailing newline.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Stdlib only. The program validates the line (single line, ASCII, 1–200 characters, at most 25 words), writes it exactly to `/output/entry.txt` with no trailing newline, reads it back to verify, and exits 0.
