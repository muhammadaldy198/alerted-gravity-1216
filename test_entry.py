import unittest

from main import TEXT


class EntryTest(unittest.TestCase):
    def test_gate(self):
        # Sealed gate: UTF-8 text of 1..179 characters, not only whitespace.
        self.assertTrue(1 <= len(TEXT) <= 179)
        self.assertTrue(TEXT.strip())
        TEXT.encode("utf-8")

    def test_receipt_chain(self):
        # Rubric nouns first: 2 A.M. time, exact money, purchase, balance.
        for anchor in ("2:12 a.m.", "$154", "trampoline", "Balance $6.40"):
            self.assertIn(anchor, TEXT)
        self.assertTrue(TEXT.startswith("2:12 a.m."))

    def test_external_actors_and_punch_last(self):
        # Two external actors change the owner's status; punch is last word.
        self.assertIn("your landlord", TEXT)
        self.assertIn("your mother", TEXT)
        self.assertTrue(TEXT.endswith("gravity."))
        # Escalation order is the joke: landlord, mother, then physics.
        self.assertLess(TEXT.index("landlord"), TEXT.index("mother"))
        self.assertLess(TEXT.index("mother"), TEXT.index("gravity"))

    def test_no_stock_cluster(self):
        for banned in ("fraud", "impulse", "savings", "haunted", "regret"):
            self.assertNotIn(banned, TEXT.lower())


if __name__ == "__main__":
    unittest.main()
