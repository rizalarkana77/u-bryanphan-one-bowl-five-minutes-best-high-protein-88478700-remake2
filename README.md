# One Bowl, Five Minutes: Best High-Protein Snack (remake 2)

![make.fun badge](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)
![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rizalarkana77/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700-remake2/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rizalarkana77/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700-remake2/reward.svg)

Second remake entry for the make.fun competition
[One Bowl, Five Minutes: Best High-Protein Snack](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700).

The one-line recipe:

> 42g protein, 5 min: mash 145g tuna with fiery sriracha mayo &
> soy, pile over steaming microwave rice with cucumber, avocado,
> sesame and torn nori. Spicy tuna roll, bowl-sized.

Earlier entries went cold and fresh (cottage cheese and chicken)
and then warm and melty (a spoonable cheeseburger bowl), so this
remake changes lane again: the flavour people queue for at a
sushi counter, rebuilt from supermarket staples. A tin of tuna
mashed with sriracha mayo and soy, piled over a microwave rice
pouch that heats in about ninety seconds while the tuna is
mashed, finished with cucumber, avocado, sesame and torn nori.
Nothing cooks from raw, so five minutes is honest. Protein math:
145g drained canned tuna is roughly 36–38g, a 250g microwave
rice pouch about 6g and half an avocado about 2g — around 45g,
so the 42g claim is conservative.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the entry —
exactly one line, the whole file within 180 characters, the
protein and time claims and both speed-critical ingredients
named — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`). Deterministic: identical bytes
every run.

## License

MIT — see [LICENSE](LICENSE).
