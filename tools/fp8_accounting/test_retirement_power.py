from unittest import TestCase
from retirement_comparison import power_quality


class BoardCoverageTests(TestCase):
    def test_frequent_regular_samples(self):
        self.assertTrue(power_quality(.999, [1.1, 1.1, 1.3])[1])

    def test_endpoints_alone(self):
        self.assertFalse(power_quality(1, [1800])[1])

    def test_long_gap_or_missing_span(self):
        self.assertFalse(power_quality(1, [1, 1, 4])[1])
        self.assertFalse(power_quality(.9, [1, 1, 1])[1])
