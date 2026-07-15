import unittest

from src.generator.dummy_data import (
    generate_order,
    generate_orders,
    generate_sample,
    generate_samples,
    next_numeric_suffix,
)
from src.models.order import VALID_STATUSES


class NextNumericSuffixTests(unittest.TestCase):
    def test_empty_list_starts_at_one(self):
        self.assertEqual(next_numeric_suffix([]), 1)

    def test_continues_after_max_existing_id(self):
        self.assertEqual(next_numeric_suffix(["S-001", "S-002", "S-010"]), 11)


class GenerateSampleTests(unittest.TestCase):
    def test_generate_sample_fields_are_within_valid_ranges(self):
        sample = generate_sample(5)
        self.assertEqual(sample.sample_id, "S-005")
        self.assertTrue(sample.name)
        self.assertTrue(0.0 < sample.avg_process_time <= 1.5)
        self.assertTrue(0.70 <= sample.yield_rate <= 0.99)
        self.assertTrue(0 <= sample.stock <= 1000)

    def test_generate_samples_have_unique_ids(self):
        samples = generate_samples(10, start_index=1)
        ids = [s.sample_id for s in samples]
        self.assertEqual(len(ids), len(set(ids)))


class GenerateOrderTests(unittest.TestCase):
    def test_generate_order_references_existing_sample(self):
        sample_ids = ["S-001", "S-002"]
        order = generate_order(1, sample_ids)
        self.assertIn(order.sample_id, sample_ids)
        self.assertIn(order.status, VALID_STATUSES)
        self.assertTrue(10 <= order.quantity <= 500)

    def test_generate_order_without_samples_raises(self):
        with self.assertRaises(ValueError):
            generate_order(1, [])

    def test_generate_orders_have_unique_ids(self):
        orders = generate_orders(20, start_index=1, sample_ids=["S-001"])
        ids = [o.order_id for o in orders]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
