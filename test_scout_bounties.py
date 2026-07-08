import unittest

from scout_bounties import opportunity_label


class BountyScoutTextTests(unittest.TestCase):
    def test_opportunity_label_is_singular_for_one_result(self):
        self.assertEqual(opportunity_label(1), "opportunity")

    def test_opportunity_label_is_plural_for_multiple_results(self):
        self.assertEqual(opportunity_label(2), "opportunities")


if __name__ == "__main__":
    unittest.main()
