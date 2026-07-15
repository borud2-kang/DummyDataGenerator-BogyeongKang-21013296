import argparse
import random
import sys

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from src.generator.dummy_data_service import DummyDataService
from src.persistence.order_repository import OrderRepository
from src.persistence.sample_repository import SampleRepository


def build_service(data_dir: str) -> DummyDataService:
    sample_repo = SampleRepository(f"{data_dir}/samples.json")
    order_repo = OrderRepository(f"{data_dir}/orders.json")
    return DummyDataService(sample_repo, order_repo)


def run_non_interactive(args: argparse.Namespace) -> None:
    if args.seed is not None:
        random.seed(args.seed)

    service = build_service(args.data_dir)

    if args.samples:
        created = service.create_samples(args.samples)
        print(f"시료 더미 데이터 {len(created)}건 생성 완료.")
    if args.orders:
        created = service.create_orders(args.orders)
        print(f"주문 더미 데이터 {len(created)}건 생성 완료.")

    summary = service.summary()
    print(f"현재 DB 상태 -> 시료 {summary['sample_count']}건, 주문 {summary['order_count']}건")


def print_menu() -> None:
    print("=" * 60)
    print(" Dummy 데이터 생성 Tool - 반도체 시료 생산주문관리")
    print("=" * 60)
    print(" [1] 시료 더미 데이터 생성")
    print(" [2] 주문 더미 데이터 생성")
    print(" [3] 시료 + 주문 한번에 생성")
    print(" [4] 현재 DB 데이터 현황 조회")
    print(" [0] 종료")


def prompt_int(message: str) -> int:
    while True:
        raw = input(message).strip()
        if raw.isdigit() and int(raw) > 0:
            return int(raw)
        print("1 이상의 정수를 입력해주세요.")


def run_interactive(data_dir: str) -> None:
    service = build_service(data_dir)
    print(f"대상 DB 경로: {data_dir}/samples.json, {data_dir}/orders.json")

    while True:
        print_menu()
        choice = input("선택 > ").strip()

        if choice == "1":
            count = prompt_int("생성할 시료 개수 > ")
            created = service.create_samples(count)
            print(f"시료 더미 데이터 {len(created)}건 생성 완료.")
            for sample in created:
                print(f"  - {sample.sample_id} | {sample.name} | 재고 {sample.stock}")
        elif choice == "2":
            count = prompt_int("생성할 주문 개수 > ")
            try:
                created = service.create_orders(count)
            except ValueError as exc:
                print(f"오류: {exc}")
                continue
            print(f"주문 더미 데이터 {len(created)}건 생성 완료.")
            for order in created:
                print(
                    f"  - {order.order_id} | {order.sample_id} | {order.customer} "
                    f"| {order.quantity}ea | {order.status}"
                )
        elif choice == "3":
            sample_count = prompt_int("생성할 시료 개수 > ")
            order_count = prompt_int("생성할 주문 개수 > ")
            created_samples = service.create_samples(sample_count)
            created_orders = service.create_orders(order_count)
            print(
                f"시료 {len(created_samples)}건, 주문 {len(created_orders)}건 생성 완료."
            )
        elif choice == "4":
            summary = service.summary()
            print(f"시료 {summary['sample_count']}건 / 주문 {summary['order_count']}건")
        elif choice == "0":
            print("종료합니다.")
            break
        else:
            print("잘못된 선택입니다.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="반도체 시료 생산주문관리 Dummy 데이터 생성 Tool")
    parser.add_argument(
        "--data-dir",
        default="../DataPersistence/data",
        help="Dummy Data를 기록할 DB(JSON) 디렉토리. 기본값: 같은 레벨의 DataPersistence/data",
    )
    parser.add_argument("--samples", type=int, default=0, help="생성할 시료 개수")
    parser.add_argument("--orders", type=int, default=0, help="생성할 주문 개수")
    parser.add_argument("--seed", type=int, default=None, help="재현 가능한 결과를 위한 랜덤 시드")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.samples or args.orders:
        run_non_interactive(args)
    else:
        run_interactive(args.data_dir)


if __name__ == "__main__":
    sys.exit(main())
