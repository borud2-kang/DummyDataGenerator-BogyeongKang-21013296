from dataclasses import dataclass, asdict

VALID_STATUSES = ("RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE")


@dataclass
class Order:
    """반도체 시료 주문 (Order) 도메인 모델.

    DataPersistence PoC의 스키마와 1:1로 호환되도록 필드명을 맞춘다.
    """

    order_id: str
    sample_id: str
    customer: str
    quantity: int
    status: str = "RESERVED"

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Order":
        return Order(
            order_id=data["order_id"],
            sample_id=data["sample_id"],
            customer=data["customer"],
            quantity=data["quantity"],
            status=data.get("status", "RESERVED"),
        )
