# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/tenma325/sleepy-owl-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/tenma325/sleepy-owl-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

Bounty: https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db

**Entry:** A tiny, sleepy owl barista in a cozy morning cafe apron, one eye half-shut and feathers slightly ruffled, carefully pouring steamed milk into a ceramic mug to reveal a hilariously crooked heart.

## The moment the picture keeps

Everything in the frame serves one instant: a very small, very tired professional doing a delicate job at the hardest possible hour. The apron and the steady pitcher say this owl takes the work seriously. The half-shut eye and the ruffled feathers say the night was short. And the heart in the foam, leaning like it is about to slide off the milk, delivers the punchline without a single word of text anywhere in the image.

## Why the crooked heart is the right heart

A perfect heart would make this a stock illustration of a barista. The lean is what gives the picture a story — effort visibly exceeding coordination — and it is also what makes the character lovable rather than merely cute. The program adds the two lines of dialogue the image cannot hold: the barista's excuse, and the regular customer who reorders the crooked heart the next day, converting a mistake into a house signature.

## How it runs

```bash
python3 main.py
```

The program reads the PNG header to confirm the picture is exactly 1024x1024, then copies `entry.png` byte-for-byte to `/output/entry.png`, so the judged file is bit-identical to the original. At 669,935 bytes it sits comfortably under the 1 MiB gate. It also prints the receipt tag, the excuse and the verdict.

## Files

- `main.py` - the entry program (Python 3, standard library only)
- `entry.png` - the entry picture (1024x1024)
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT - see `LICENSE` for the full text.

*Poured at half vision, reordered by name.*
