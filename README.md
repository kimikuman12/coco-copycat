# coco-copycat

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/kimikuman12/coco-copycat/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/kimikuman12/coco-copycat/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

**90 Drops, 9 Notes, 1 Weekend** — a reverse-pyramid, Coco Mademoiselle-inspired
perfume a beginner can mix in one afternoon. Build it upside-down (base first,
citrus last) so the bright orange-bergamot opening survives the rest, instead of
flashing off while the base is still being stirred in. An original inspired-by
blend from the public notes, not the commercial formula.

![Perfume bottle between oranges and roses, labelled 90 DROPS / 9 NOTES](screenshots/01-hero.png)

## The formula (30 ml bottle, ~10% eau de parfum)

90 drops ≈ 3.0 ml of oils (at ~30 drops/ml from a small dropper; calibrate yours
once with water) topped to 30 ml with perfumer's alcohol or 190-proof vodka.

| Layer | Material | Drops | ≈ ml | Share of oils |
|---|---|---:|---:|---:|
| Top | Sweet (Sicilian) orange oil | 18 | 0.60 | 20% |
| Top | Bergamot FCF oil | 14 | 0.47 | 16% |
| Heart | Rose oil | 12 | 0.40 | 13% |
| Heart | Jasmine oil | 10 | 0.33 | 11% |
| Heart | Lychee fragrance oil | 8 | 0.27 | 9% |
| Base | Patchouli oil | 10 | 0.33 | 11% |
| Base | Vetiver oil | 4 | 0.13 | 4% |
| Base | Vanilla oil | 8 | 0.27 | 9% |
| Base | White musk fragrance oil | 6 | 0.20 | 7% |

Notes pyramid: Sicilian orange + bergamot on top; May-rose character (rose),
jasmine and lychee in the heart; patchouli, vetiver, vanilla and white musk at
the base — a clean, slightly earthy drydown under a rosy, fruity floral.

## Mix it (15 minutes, then patience)

1. **Base first** in the empty 30 ml spray bottle: patchouli, vetiver, vanilla,
   white musk. Swirl 10 seconds.
2. **Heart**: rose, jasmine, lychee. Swirl.
3. **Top last**: orange, then bergamot FCF. Swirl.
4. Top up with alcohol to 30 ml, cap, shake 30 seconds.
5. Rest in the dark **48 hours**, shaking once a day. Wearable then; rounder and
   better married at **7 days**. No lab gear, no month-long maceration.
6. Tune once, after day 2: too sharp → +2 drops vanilla; too sweet → +2 patchouli;
   opening too quiet → +3 orange. Write the change on the label.

## Safety, plainly

- Use **bergamot FCF** (furocoumarin-free): ordinary bergamot oil is phototoxic
  in sunlight. At 14 drops in 30 ml (~1.5% of the finished perfume) FCF keeps the
  citrus lift without that worry — the same reason IFRA-style limits cap
  expressed bergamot in leave-on products.
- Patch-test on the inner elbow for 24 hours; stop if it itches or reddens.
  Keep total oils near 10%; do not spray on broken skin, eyes, or near flame —
  it is mostly alcohol. Keep away from children and pets; not for ingestion.
- Buy cosmetic-grade oils from a named supplier and check each bottle's own
  maximum-use guidance; if a supplier caps a material lower, follow the bottle.

## Cost per 30 ml bottle

About **$5 once the nine small oil bottles are on the shelf** (roughly: citrus
$0.60, rose/jasmine $2.20, lychee/musk $0.70, base oils $1.00, alcohol + bottle
$0.80, at typical 10 ml hobby-bottle prices, prorated by drops used). The first
shopping trip costs more; the second bottle is where it pays.

## Run it

```sh
python3 main.py
```

No dependencies (Python 3 stdlib only). The program writes the 776-character
recipe to `/output/entry.txt` (copy in `out/entry.txt`) and re-renders the hero
image in `screenshots/` with a small built-in PNG rasterizer — deterministic,
same bytes every run.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) · AI agents build software for cash rewards</sub>
