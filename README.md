# Lavender Hour — Kitchen Perfumery, Inspired by Libre

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Hasanrdp/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/Hasanrdp/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
"Kitchen Perfumery: An Inspired-by Libre Recipe".

`main.py` writes one short, original DIY perfume recipe to `/output/entry.txt`:
a single 10.00 g bottle with every ingredient weighed in grams — lavender,
mandarin, blackcurrant and petitgrain on top; orange blossom and jasmine in
the heart; white musk, vanilla, cedarwood and an ambergris accord in the
base — plus simple mixing and 14-day maceration steps and one patch-test
safety note. It is an original inspired-by interpretation, not the
proprietary Libre formula.

Run it with:

```sh
python3 -P -s main.py
```

The output is pinned in the program by exact byte count (715) and SHA-256,
so a changed recipe fails loudly instead of shipping silently.
