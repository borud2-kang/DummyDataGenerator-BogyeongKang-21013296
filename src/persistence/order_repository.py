from typing import List

from src.models.order import Order
from src.persistence.json_repository import JsonRepository

DEFAULT_FILE_PATH = "../DataPersistence/data/orders.json"


class OrderRepository(JsonRepository[Order]):
    def __init__(self, file_path: str = DEFAULT_FILE_PATH):
        super().__init__(
            file_path=file_path,
            to_dict=lambda order: order.to_dict(),
            from_dict=Order.from_dict,
            id_field="order_id",
        )

    def find_by_status(self, status: str) -> List[Order]:
        return self.find(lambda order: order.status == status)

    def find_by_sample(self, sample_id: str) -> List[Order]:
        return self.find(lambda order: order.sample_id == sample_id)
