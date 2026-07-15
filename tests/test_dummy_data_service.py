import shutil
import tempfile
import unittest
from pathlib import Path

from src.generator.dummy_data_service import DummyDataService
from src.persistence.order_repository import OrderRepository
from src.persistence.sample_repository import SampleRepository


class DummyDataServiceTests(unittest.TestCase):
    def setUp(self):
        self._tmp_dir = tempfile.mkdtemp()
        self._sample_repo = SampleRepository(f"{self._tmp_dir}/samples.json")
        self._order_repo = OrderRepository(f"{self._tmp_dir}/orders.json")
        self._service = DummyDataService(self._sample_repo, self._order_repo)

    def tearDown(self):
        shutil.rmtree(self._tmp_dir, ignore_errors=True)

    def test_create_samples_persists_to_json_file(self):
        self._service.create_samples(3)

        self.assertEqual(len(self._sample_repo.get_all()), 3)
        self.assertTrue(Path(f"{self._tmp_dir}/samples.json").exists())

        reloaded = SampleRepository(f"{self._tmp_dir}/samples.json")
        self.assertEqual(len(reloaded.get_all()), 3)

    def test_create_orders_requires_existing_samples(self):
        with self.assertRaises(ValueError):
            self._service.create_orders(5)

    def test_create_orders_references_created_samples(self):
        samples = self._service.create_samples(2)
        sample_ids = {s.sample_id for s in samples}

        orders = self._service.create_orders(10)

        self.assertEqual(len(self._order_repo.get_all()), 10)
        for order in orders:
            self.assertIn(order.sample_id, sample_ids)

    def test_repeated_generation_does_not_collide_ids(self):
        self._service.create_samples(3)
        self._service.create_samples(3)

        ids = [s.sample_id for s in self._sample_repo.get_all()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 6)

    def test_summary_reports_counts(self):
        self._service.create_samples(2)
        self._service.create_orders(4)

        summary = self._service.summary()

        self.assertEqual(summary["sample_count"], 2)
        self.assertEqual(summary["order_count"], 4)


if __name__ == "__main__":
    unittest.main()
