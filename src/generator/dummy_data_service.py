from typing import List

from src.generator.dummy_data import (
    generate_orders,
    generate_samples,
    next_numeric_suffix,
)
from src.models.order import Order
from src.models.sample import Sample
from src.persistence.order_repository import OrderRepository
from src.persistence.sample_repository import SampleRepository


class DummyDataService:
    """더미 시료/주문 데이터를 생성하여 연결된 JSON DB(리포지토리)에 반영한다."""

    def __init__(self, sample_repo: SampleRepository, order_repo: OrderRepository):
        self._sample_repo = sample_repo
        self._order_repo = order_repo

    def create_samples(self, count: int) -> List[Sample]:
        existing_ids = [s.sample_id for s in self._sample_repo.get_all()]
        start_index = next_numeric_suffix(existing_ids)
        samples = generate_samples(count, start_index)
        for sample in samples:
            self._sample_repo.create(sample)
        return samples

    def create_orders(self, count: int) -> List[Order]:
        sample_ids = [s.sample_id for s in self._sample_repo.get_all()]
        if not sample_ids:
            raise ValueError(
                "등록된 시료가 없습니다. 먼저 시료 더미 데이터를 생성해주세요."
            )
        existing_ids = [o.order_id for o in self._order_repo.get_all()]
        start_index = next_numeric_suffix(existing_ids)
        orders = generate_orders(count, start_index, sample_ids)
        for order in orders:
            self._order_repo.create(order)
        return orders

    def summary(self) -> dict:
        return {
            "sample_count": len(self._sample_repo.get_all()),
            "order_count": len(self._order_repo.get_all()),
        }
