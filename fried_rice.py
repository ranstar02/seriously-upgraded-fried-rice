#!/usr/bin/env python3
"""Nasi Goreng Sultan -- The Seriously Upgraded Fried Rice Recipe.

A deterministic, dependency-free CLI that prints a scaled fried-rice
recipe: ingredients, step-by-step method, pro upgrades, variations and
wok-hei tips. No network, no randomness, no dates -- same input,
same output, every time.

Usage:
    python3 fried_rice.py [--servings N] [--spice mild|medium|hot]
                          [--protein chicken|shrimp|tofu|beef]
"""

import argparse
import sys

TITLE = "NASI GORENG SULTAN -- The Seriously Upgraded Fried Rice Recipe"

INTRO = (
    "Why is this one 'seriously upgraded'? Because it treats fried rice "
    "like a craft, not leftovers duty. Day-old cold rice (grains stay "
    "separate, never mushy), a wok heated until it smokes for real wok "
    "hei, a golden egg ribbon folded through the rice, kecap manis "
    "caramelised on the hot steel until it turns glossy and smoky, and a "
    "snowfall of crispy fried shallots on top. Street-food soul, "
    "five-star technique."
)

# Base amounts are per serving; quantities scale linearly with --servings.
# Each entry: (name, amount per serving, unit)
INGREDIENTS = [
    ("Nasi putih dingin (sisa semalam)", 200, "g"),
    ("Telur ayam", 1, "butir"),
    ("Bawang putih, cincang halus", 2, "siung"),
    ("Bawang merah, iris tipis", 2, "siung"),
    ("Cabai merah, iris serong", 1, "buah"),
    ("Kecap manis", 1, "sdm"),
    ("Kecap asin", 1, "sdt"),
    ("Saus tiram", 1, "sdt"),
    ("Minyak goreng", 1, "sdm"),
    ("Daun bawang, iris", 1, "batang"),
    ("Bawang goreng renyah", 1, "sdm"),
    ("Acar timun", 2, "sdm"),
    ("Kerupuk", 4, "keping"),
]

PROTEIN_AMOUNTS = {
    "chicken": ("Ayam, potong dadu kecil", 100, "g"),
    "shrimp": ("Udang kupas", 80, "g"),
    "tofu": ("Tahu, potong dadu, goreng dulu", 100, "g"),
    "beef": ("Daging sapi, iris tipis", 100, "g"),
}

SPICE_CHILLI = {"mild": 0, "medium": 1, "hot": 3}

EQUIPMENT = [
    "Wok (baja karbon lebih baik daripada wajan datar)",
    "Spatula wok / sodet",
    "Mangkuk kecil untuk telur kocok",
    "Piring saji hangat",
]

STEPS = [
    "Panaskan wok dengan api besar sampai benar-benar berasap "
    "(2-3 menit). Wok yang belum berasap = nasi lembek, tanpa wok hei.",
    "Tuang minyak, putar wok sampai seluruh permukaan terlumur. "
    "Minyak harus berkilau dan mengalir seperti air.",
    "Tuang telur kocok, orak-arik cepat 20 detik sampai setengah matang, "
    "lalu angkat dan sisihkan. Telur pita: lembut, bukan kering.",
    "Tumis bawang putih, bawang merah, dan cabai sampai harum dan "
    "pinggirannya mulai keemasan (30-45 detik). Jangan sampai gosong.",
    "Masukkan protein, masak sampai matang dan pinggirannya sedikit "
    "kecokelatan. Sisihkan ke pinggir wok.",
    "Masukkan nasi dingin, tekan-tekan gumpalan dengan spatula sampai "
    "butirannya terpisah. Biarkan 30 detik tanpa diaduk supaya bagian "
    "bawahnya sedikit gosong dan berasap -- itulah wok hei.",
    "Tuang kecap manis di pinggir wok yang panas (bukan di atas nasi) "
    "supaya mengkaramel sebelum diaduk. Tambahkan kecap asin dan saus "
    "tiram, aduk cepat sampai semua nasi berkilau cokelat keemasan.",
    "Kembalikan telur orak-arik, aduk rata, lalu toss wok 3-4 kali "
    "dengan gerakan melempar supaya nasi 'menari' di atas api.",
    "Matikan api, masukkan daun bawang, aduk sekali lagi. Cicipi, "
    "koreksi asin-manisnya.",
    "Sajikan di piring hangat, taburi bawang goreng renyah, "
    "dampingi acar timun dan kerupuk. Makan selagi mengepul.",
]

UPGRADES = [
    ("Nasi semalam, bukan nasi baru", "Nasi dingin semalaman kehilangan "
     "kelembapan permukaan, jadi butirannya tidak menggumpal dan bisa "
     "digosongkan di wok tanpa jadi bubur."),
    ("Wok berasap sebelum minyak masuk", "Baja panas membakar minyak "
     "seketika dan memberi aroma asap khas restoran (wok hei) yang "
     "tidak bisa ditiru api kecil."),
    ("Telur pita, bukan telur hancur", "Telur dimasak terpisah dan "
     "dimasukkan di akhir, jadi tetap lembut seperti pita emas di "
     "antara nasi, bukan remah kering."),
    ("Kecap manis dikaramel di pinggir wok", "Kecap yang menyentuh baja "
     "panas berubah jadi karamel berasap -- manisnya lebih dalam, "
     "warnanya lebih cantik, tanpa bikin nasi basah."),
    ("Bawang goreng di akhir, bukan di awal", "Ditabur setelah api "
     "mati, bawang goreng tetap renyah sampai suapan terakhir dan "
     "memberi kontras tekstur."),
    ("Biarkan nasi diam 30 detik", "Jeda tanpa mengaduk memberi kerak "
     "tipis kecokelatan di dasar wok -- rasa gosong ringan yang "
     "membuat nasi goreng terasa 'dimasak', bukan 'dipanaskan'."),
    ("Piring hangat", "Nasi goreng yang mendarat di piring dingin "
     "langsung kehilangan uap dan aromanya. Piring hangat menjaga "
     "semua yang sudah diperjuangkan di wok."),
]

VARIATIONS = [
    ("Nasi Goreng Kampung", "Tanpa kecap manis, pakai terasi bakar dan "
     "cabai rawit -- pedas, gurih, dan sangat Indonesia."),
    ("Nasi Goreng Seafood Sultan", "Protein udang + cumi, tambahkan "
     "sedikit mentega di akhir untuk kilau dan aroma mewah."),
    ("Nasi Goreng Vegetarian", "Protein tahu goreng + jamur, saus tiram "
     "diganti saus jamur, tetap pakai telur pita."),
]

WOK_HEI_TIPS = [
    "Gunakan api terbesar yang kompor Anda punya -- wok hei lahir dari panas, bukan dari waktu.",
    "Jangan memenuhi wok: masak maksimal 2 porsi sekali jalan, kalau tidak nasi malah dikukus.",
    "Nasi harus dingin dan kering; nasi hangat = nasi lengket.",
    "Semua bahan sudah disiapkan sebelum api menyala -- nasi goreng matang dalam 5 menit, tidak ada waktu mengiris di tengah jalan.",
]


def format_amount(amount, unit):
    """Render a scaled amount, dropping the trailing .0 for whole numbers."""
    if float(amount).is_integer():
        return "%d %s" % (int(amount), unit)
    return "%g %s" % (amount, unit)


def build_recipe(servings, spice, protein):
    """Return the full recipe text for the given options."""
    lines = []
    lines.append("=" * 64)
    lines.append(TITLE)
    lines.append("=" * 64)
    lines.append("")
    lines.append(INTRO)
    lines.append("")
    lines.append("Porsi: %d  |  Pedas: %s  |  Protein: %s"
                 % (servings, spice, protein))
    lines.append("")

    lines.append("BAHAN (untuk %d porsi)" % servings)
    lines.append("-" * 64)
    for name, per_serving, unit in INGREDIENTS:
        amount = per_serving * servings
        if name.startswith("Cabai"):
            amount = SPICE_CHILLI[spice] * servings
            if amount == 0:
                lines.append("  - %s: skip (level mild)" % name)
                continue
        lines.append("  - %s: %s" % (name, format_amount(amount, unit)))
    pname, pamount, punit = PROTEIN_AMOUNTS[protein]
    lines.append("  - %s: %s"
                 % (pname, format_amount(pamount * servings, punit)))
    lines.append("")

    lines.append("PERALATAN")
    lines.append("-" * 64)
    for item in EQUIPMENT:
        lines.append("  - %s" % item)
    lines.append("")

    lines.append("LANGKAH")
    lines.append("-" * 64)
    for i, step in enumerate(STEPS, 1):
        lines.append("%2d. %s" % (i, step))
    lines.append("")

    lines.append("UPGRADES -- kenapa resep ini naik kelas")
    lines.append("-" * 64)
    for i, (name, desc) in enumerate(UPGRADES, 1):
        lines.append("%d. %s: %s" % (i, name, desc))
    lines.append("")

    lines.append("VARIASI")
    lines.append("-" * 64)
    for i, (name, desc) in enumerate(VARIATIONS, 1):
        lines.append("%d. %s: %s" % (i, name, desc))
    lines.append("")

    lines.append("TIPS WOK HEI")
    lines.append("-" * 64)
    for tip in WOK_HEI_TIPS:
        lines.append("  - %s" % tip)
    lines.append("")
    lines.append("Selamat memasak -- nasi goreng sultan, di dapur sendiri.")
    return "\n".join(lines)


def parse_args(argv):
    """Parse CLI options; unknown args print usage and exit with code 2."""
    parser = argparse.ArgumentParser(
        prog="fried_rice.py",
        description="Nasi Goreng Sultan -- The Seriously Upgraded "
                    "Fried Rice Recipe.",
        usage="%(prog)s [--servings N] [--spice mild|medium|hot] "
              "[--protein chicken|shrimp|tofu|beef]")
    parser.add_argument("--servings", type=int, default=2,
                        help="jumlah porsi (default: 2)")
    parser.add_argument("--spice", default="medium",
                        choices=["mild", "medium", "hot"],
                        help="level pedas (default: medium)")
    parser.add_argument("--protein", default="chicken",
                        choices=["chicken", "shrimp", "tofu", "beef"],
                        help="protein utama (default: chicken)")
    args = parser.parse_args(argv)
    if args.servings < 1:
        parser.error("--servings harus >= 1")
    return args


def main(argv=None):
    args = parse_args(argv)
    print(build_recipe(args.servings, args.spice, args.protein))
    return 0


if __name__ == "__main__":
    sys.exit(main())
