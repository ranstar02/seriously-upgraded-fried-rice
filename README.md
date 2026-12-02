# Nasi Goreng Sultan — The Seriously Upgraded Fried Rice Recipe

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

A dependency-free Python 3 CLI that prints a seriously upgraded fried
rice recipe: scaled ingredients, numbered steps, pro upgrades,
variations, and wok-hei tips. No network, no randomness — same input,
same output, every time.

The upgrade is in the technique, not the shopping list: day-old cold
rice, a wok heated until it smokes, a golden egg ribbon, kecap manis
caramelised on the hot steel, and crispy fried shallots on top.

## Run it

```bash
python3 fried_rice.py
python3 fried_rice.py --servings 4 --spice hot --protein shrimp
python3 fried_rice.py --servings 1 --spice mild --protein tofu
```

Options:

- `--servings N` — number of servings (default: 2)
- `--spice mild|medium|hot` — chilli level (default: medium)
- `--protein chicken|shrimp|tofu|beef` — main protein (default: chicken)

Unknown arguments print usage and exit with code 2.

Example output (shortened):

```text
================================================================
NASI GORENG SULTAN -- The Seriously Upgraded Fried Rice Recipe
================================================================

Why is this one 'seriously upgraded'? Because it treats fried rice
like a craft, not leftovers duty. Day-old cold rice ...

Porsi: 2  |  Pedas: medium  |  Protein: chicken

BAHAN (untuk 2 porsi)
----------------------------------------------------------------
  - Nasi putih dingin (sisa semalam): 400 g
  - Telur ayam: 2 butir
  - Kecap manis: 2 sdm
  ...

LANGKAH
----------------------------------------------------------------
 1. Panaskan wok dengan api besar sampai benar-benar berasap ...
```

## Upgrades

1. **Nasi semalam, bukan nasi baru** — cold rice stays separate, never mushy.
2. **Wok berasap sebelum minyak masuk** — real wok hei, the smoky breath of the wok.
3. **Telur pita, bukan telur hancur** — egg cooked separately, folded in soft at the end.
4. **Kecap manis dikaramel di pinggir wok** — caramelised on hot steel, glossy and smoky.
5. **Bawang goreng di akhir** — stays crispy to the last bite.
6. **Biarkan nasi diam 30 detik** — a light charred crust at the bottom of the wok.
7. **Piring hangat** — a warm plate keeps the steam and aroma alive.

## Tests

```bash
python3 -m unittest test_fried_rice.py -v
```

## License

MIT — see [LICENSE](LICENSE).
