# DummyDataGenerator

반도체 시료 생산주문관리 시스템의 **Dummy 데이터 생성 Tool** PoC.

Test 를 위한 시료(Sample)/주문(Order) Dummy Data 를 생성하여, [DataPersistence](../DataPersistence) PoC 가
사용하는 JSON DB(`data/samples.json`, `data/orders.json`)에 그대로 추가한다.

## 구조

```
DummyDataGenerator/
├── main.py                          # 콘솔 진입점 (대화형 메뉴 / CLI 인자 모두 지원)
├── src/
│   ├── models/                      # Sample, Order 도메인 모델 (DataPersistence와 동일 스키마)
│   ├── persistence/                 # JSON 파일 기반 리포지토리 (DataPersistence와 동일한 저장 방식)
│   └── generator/
│       ├── dummy_data.py            # 랜덤 더미 데이터 생성 로직 (이름 풀, ID 채번 등)
│       └── dummy_data_service.py    # 생성 + 리포지토리 저장을 묶는 서비스 계층
└── tests/                           # 생성 로직 및 저장 연동 단위 테스트
```

`src/models`, `src/persistence` 는 DataPersistence PoC의 `Sample`/`Order`/`JsonRepository`와
필드명·저장 포맷(JSON 배열, UTF-8, 전체 리라이트 방식)이 1:1로 호환되도록 동일하게 구현했다.
그 결과 두 PoC가 같은 `data/*.json` 파일을 안전하게 공유할 수 있다.

## 실행 방법

```bash
# 대화형 메뉴로 실행 (기본 대상 DB: 같은 레벨의 ../DataPersistence/data)
python main.py

# CLI 인자로 바로 생성 (스크립트/CI에서 사용)
python main.py --samples 10 --orders 30

# 대상 DB 디렉토리와 랜덤 시드를 직접 지정
python main.py --samples 5 --orders 20 --data-dir ../DataPersistence/data --seed 42
```

옵션이 없다면 대화형 메뉴가 실행되고, `--samples`/`--orders` 중 하나라도 지정하면
비대화형 모드로 즉시 생성 후 종료한다.

## 생성 규칙

- **시료(Sample)**: `sample_id`(`S-001`, `S-002`, ...), `name`(실제 반도체 시료명 풀 + 순번),
  `avg_process_time`(0.2~1.5 min/ea), `yield_rate`(0.70~0.99), `stock`(0~1000).
- **주문(Order)**: `order_id`(`ORD-0001`, ...), `sample_id`는 반드시 기존에 등록된 시료를 참조,
  `customer`(회사/연구실 이름 풀), `quantity`(10~500), `status`는 `RESERVED/REJECTED/PRODUCING/
  CONFIRMED/RELEASE` 중 하나(모니터링·생산라인·출고 기능을 골고루 검증할 수 있도록 가중치를 두어 분포시킴).
- ID는 기존 DB에 저장된 데이터의 숫자 접미사 중 최댓값 다음 번호부터 채번하여, 여러 번 실행해도
  기존 데이터와 충돌하지 않는다.
- 주문 더미 데이터는 등록된 시료가 1건 이상 있어야 생성할 수 있다(참조 무결성 보장).

## 테스트

```bash
python -m unittest discover tests -v
```
