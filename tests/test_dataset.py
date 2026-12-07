import unittest
from analysis.domain import validate
from analysis.datasets import load


class DatasetTest(unittest.TestCase):
    def test_reject_empty_input(self):
        rows = load([])[0]
        with self.assertRaises(ValueError):
            validate(rows.iloc[:0])

    def test_sample_schema(self):
        validate(load([])[0])
