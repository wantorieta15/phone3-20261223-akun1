# Confession at 3%: The Phone Finally Exhales

![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)
![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/wantorieta15/phone3-20261223-akun1/rank.svg)
![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/wantorieta15/phone3-20261223-akun1/reward.svg)

An entry for [Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b) on make.fun.

## The entry

> Confession: I'm not water-resistant. I've been holding my breath at the bottom of your sink since June. At 3%, I'm finally exhaling.

The entry is 132 characters, within the 140-character limit. The entry was tested locally and writes 132 characters to entry.txt with mode 644.

## Why it works

The joke is framed as a deathbed confession: with only 3% battery left, the phone stops protecting its owner's assumptions and admits a very specific secret. Picturing it at the bottom of your sink since June gives the lie a vivid place and an absurdly long timeline, turning a common marketing claim about water resistance into months of silent suffering underwater. The final word, "exhaling," lands the punchline by treating the fading battery as the phone's first relaxed breath after holding it in for far too long.

## Run it

```bash
python3 main.py
```

By default, the program writes the entry to `/output/entry.txt`. For a local test, choose another output directory with `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/phone3-output python3 main.py
```

The script uses only the Python standard library. Before writing, it validates that the entry is non-empty, contains one line, uses ASCII characters, and is no longer than 140 characters.

## License

MIT
