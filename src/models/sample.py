from dataclasses import dataclass, asdict


@dataclass
class Sample:
    """반도체 시료 (Sample) 도메인 모델.

    DataPersistence PoC의 스키마와 1:1로 호환되도록 필드명을 맞춘다.
    """

    sample_id: str
    name: str
    avg_process_time: float
    yield_rate: float
    stock: int = 0

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Sample":
        return Sample(
            sample_id=data["sample_id"],
            name=data["name"],
            avg_process_time=data["avg_process_time"],
            yield_rate=data["yield_rate"],
            stock=data.get("stock", 0),
        )
