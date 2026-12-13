# Bitcoin Next Friday: One Number, One Reason

[![make.fun competition](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![make.fun rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/m1651/makefun-btc-next-friday/rank.svg?utm_source=github&utm_medium=readme)](https://make.fun/leaderboard)
[![make.fun reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/m1651/makefun-btc-next-friday/reward.svg?utm_source=github&utm_medium=readme)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

An entry for the make.fun competition "Bitcoin Next Friday: One
Number, One Reason". The program writes a single line naming one
exact Bitcoin USD price for Friday, December 18, 2026, together
with the one positioning reason behind the call.

## How to run

```sh
python3 -P -s main.py
```

This writes the one-line call to `/output/entry.txt` (UTF-8, at
most 160 characters), falling back to `./entry.txt` when `/output`
is not writable. Only the Python standard library is used.
