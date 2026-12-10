# Baccarat Rouge 540: Write the Home Recipe

[![make.fun](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/agitdut/br540-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![Reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/agitdut/br540-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

A short DIY recipe that recreates the Baccarat Rouge 540 scent at home from
its public notes: saffron and jasmine on top, amberwood and ambergris in the
heart, and fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.

`main.py` (Python 3.13, standard library only) writes the recipe to
`/output/entry.txt` — ingredients with measured drops, the order to blend,
dilution to a wearable 15% EDP, a 4-week maceration, and plain notes on how
to wear, store, and judge when the blend has settled.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: every run writes byte-identical text, 1–1000
characters of UTF-8, as the bounty gate requires.
