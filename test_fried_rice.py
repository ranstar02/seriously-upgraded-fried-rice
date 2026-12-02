#!/usr/bin/env python3
"""Tests for fried_rice.py (stdlib unittest only)."""

import subprocess
import sys
import unittest

PROG = "fried_rice.py"


def run(*args):
    return subprocess.run(
        [sys.executable, PROG, *args],
        capture_output=True, text=True, timeout=30)


class TestFriedRice(unittest.TestCase):
    def test_default_run_exits_zero(self):
        result = run()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Nasi Goreng", result.stdout)
        self.assertIn("UPGRADES", result.stdout)
        self.assertIn("VARIASI", result.stdout)
        self.assertIn("TIPS WOK HEI", result.stdout)

    def test_default_ingredients_and_steps(self):
        result = run()
        self.assertIn("Nasi putih dingin", result.stdout)
        self.assertIn("Kecap manis", result.stdout)
        self.assertIn("Bawang goreng", result.stdout)
        self.assertIn("Wok", result.stdout)
        # Step numbering is present
        self.assertIn("1.", result.stdout)
        self.assertIn("10.", result.stdout)

    def test_servings_scaling(self):
        one = run("--servings", "1").stdout
        four = run("--servings", "4").stdout
        self.assertIn("200 g", one)        # 1 x 200 g nasi
        self.assertIn("800 g", four)       # 4 x 200 g nasi
        self.assertIn("4 butir", four)     # 4 x 1 telur

    def test_spice_levels(self):
        mild = run("--spice", "mild").stdout
        hot = run("--spice", "hot").stdout
        self.assertIn("skip (level mild)", mild)
        self.assertIn("6 buah", hot)       # 3 cabai x 2 porsi

    def test_protein_choices(self):
        for protein, keyword in [
                ("chicken", "Ayam"), ("shrimp", "Udang"),
                ("tofu", "Tahu"), ("beef", "Daging sapi")]:
            result = run("--protein", protein)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(keyword, result.stdout)

    def test_unknown_argument_exits_two(self):
        result = run("--tidak-ada")
        self.assertEqual(result.returncode, 2)
        self.assertIn("usage", result.stderr.lower())

    def test_invalid_spice_exits_two(self):
        result = run("--spice", "inferno")
        self.assertEqual(result.returncode, 2)

    def test_deterministic_output(self):
        first = run("--servings", "3", "--spice", "hot",
                    "--protein", "tofu").stdout
        second = run("--servings", "3", "--spice", "hot",
                     "--protein", "tofu").stdout
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
