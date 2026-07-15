import random
import re
from typing import List

from src.models.order import VALID_STATUSES, Order
from src.models.sample import Sample

# 시료명은 실제 반도체 시료 이름 풀에서 뽑되, 동일 이름 중복 생성을 막기 위해
# 뒤에 순번 접미사를 붙인다 (ex. "실리콘 웨이퍼-8인치 #03").
SAMPLE_NAME_POOL = [
    "실리콘 웨이퍼-8인치",
    "실리콘 웨이퍼-12인치",
    "GaN 에피택셜-4인치",
    "SiC 파워기판-6인치",
    "포토레지스트-PR7",
    "산화막 웨이퍼-SiO2",
    "질화막 웨이퍼-Si3N4",
    "게르마늄 기판-4인치",
    "사파이어 기판-6인치",
    "인듐인 웨이퍼-InP",
]

CUSTOMER_POOL = [
    "삼성전자 파운드리",
    "SK하이닉스",
    "LG이노텍",
    "DB하이텍",
    "한국나노기술원",
    "서울대 반도체연구실",
    "카이스트 소재연구실",
    "팹리스코리아",
    "퀀텀세미컨덕터",
    "그린실리콘랩",
]

# 신규 주문 생성 시 어느 상태로 만들지에 대한 가중치.
# 모니터링/생산라인/출고 처리 기능을 골고루 테스트할 수 있도록 다양한 상태를 섞는다.
STATUS_WEIGHTS = {
    "RESERVED": 3,
    "PRODUCING": 2,
    "CONFIRMED": 2,
    "RELEASE": 2,
    "REJECTED": 1,
}

_ID_NUMBER_RE = re.compile(r"(\d+)$")


def next_numeric_suffix(existing_ids: List[str]) -> int:
    """기존 ID들의 숫자 접미사 중 최댓값 + 1을 반환한다 (중복 없는 신규 ID 채번)."""
    max_seen = 0
    for entity_id in existing_ids:
        match = _ID_NUMBER_RE.search(entity_id)
        if match:
            max_seen = max(max_seen, int(match.group(1)))
    return max_seen + 1


def generate_sample(index: int) -> Sample:
    base_name = random.choice(SAMPLE_NAME_POOL)
    return Sample(
        sample_id=f"S-{index:03d}",
        name=f"{base_name} #{index:02d}",
        avg_process_time=round(random.uniform(0.2, 1.5), 2),
        yield_rate=round(random.uniform(0.70, 0.99), 2),
        stock=random.randint(0, 1000),
    )


def generate_samples(count: int, start_index: int) -> List[Sample]:
    return [generate_sample(start_index + offset) for offset in range(count)]


def _pick_status() -> str:
    statuses = list(STATUS_WEIGHTS.keys())
    weights = list(STATUS_WEIGHTS.values())
    return random.choices(statuses, weights=weights, k=1)[0]


def generate_order(index: int, sample_ids: List[str]) -> Order:
    if not sample_ids:
        raise ValueError("주문을 생성하려면 최소 1개 이상의 시료가 필요합니다.")
    return Order(
        order_id=f"ORD-{index:04d}",
        sample_id=random.choice(sample_ids),
        customer=random.choice(CUSTOMER_POOL),
        quantity=random.randint(10, 500),
        status=_pick_status(),
    )


def generate_orders(count: int, start_index: int, sample_ids: List[str]) -> List[Order]:
    return [generate_order(start_index + offset, sample_ids) for offset in range(count)]


assert set(STATUS_WEIGHTS.keys()) == set(VALID_STATUSES)
