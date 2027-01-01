import unittest

from check_draft import check, load_facts

FACTS = load_facts("sample/fact_bank.csv")


class CheckDraftTests(unittest.TestCase):
    def test_verified_number_passes(self):
        self.assertEqual(check("It opened in 2019.", FACTS)[0], [])

    def test_unknown_number_is_flagged(self):
        self.assertEqual(check("Over 12,000 customers.", FACTS)[0], ["12000 is not in the fact bank."])

    def test_outdated_fact_is_flagged(self):
        self.assertIn("Historical", check("It costs AED 65.", FACTS)[0][0])

    def test_list_numbers_are_ignored(self):
        self.assertEqual(check("1. Visit\n2. Order", FACTS)[0], [])

    def test_gap_is_reported(self):
        self.assertEqual(check("[NEEDS FACT: price]", FACTS)[0], ["Still needs a fact: price"])


if __name__ == "__main__":
    unittest.main()
