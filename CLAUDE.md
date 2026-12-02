# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 응답 규칙

- 답은 한국어로 한다.
- 숫자를 답할 때는 반드시 코드를 실행해서 구하고, 그 코드를 `analysis/`에 파일로 저장한다. 답에 저장한 파일 경로를 함께 적는다.

## 프로젝트

모두마켓(가상 온라인몰, 합성 데이터)의 주문·웹 이벤트 데이터로 마케팅팀장의 질문에 답하고 대시보드를 만드는 분석 파이프라인. 며칠에 걸친 수업 과제이며, 날마다 파일이 더해진다(`definitions.py`, `dashboard/`, `.claude/skills/`, `run_pipeline.sh` 등 예정). 수업 과제·참고 문서·도구는 이 저장소 밖의 수업 키트(di-kit)에 있다.

핵심 질문(`input/context.md`): "9월 첫 구매 고객이 8월 고객보다 재구매를 덜 하나? 왜? 9월 소셜 광고 첫구매 쿠폰 캠페인 `FALL_FIRST`를 계속해야 하나?" 팀장이 매달 같은 질문을 다시 받으므로, **새 데이터가 들어오면 다시 돌려 결과를 갱신할 수 있어야 한다** (날짜·월을 하드코딩하지 말고 데이터에서 도출).

## 실행

- Python 3 + pandas 사용 가능. 아직 빌드·테스트·린트 설정은 없다.
- 파이프라인 진입점은 Day 4에 `run_pipeline.sh`로 만들 예정 — 만들면 README.md의 '실행' 절도 갱신한다.

## 폴더 규칙

- `input/data/` — 원본 CSV. **절대 수정하지 않는다.** 스키마는 `input/data/README.md`.
- `analysis/` — 분석 코드.
- `outputs/` — `answer.md`, `dashboard.html`, `memo.md`, `next_month.md`.
- `notes/` — 날마다의 기록지(`D1.md` …). 제출물이므로 사용자가 쓰는 답란을 임의로 채우지 않는다.
- `practice/`, `input/data_before/` 는 `.gitignore` 대상(연습용·이전 데이터).

## 데이터 모델에서 틀리기 쉬운 점

- **고객 = `member_id`.** `orders.csv`에는 `customer_id`(주문 시점 고객 번호)만 있으므로 `customers.csv`로 `member_id`에 조인해야 한다. 한 회원이 여러 `customer_id`를 가질 수 있다.
- **유효 주문**은 다음 셋을 모두 제외한 주문이다: ① `status == canceled` ② `order_id`가 `C`로 시작하는 취소 전표 ③ 취소 전표의 `ref_order_id`가 가리키는 원 주문. 원 주문과 취소 전표가 다른 달에 있을 수 있으니 ③은 전체 기간 기준으로 판정한다. 조건끼리 겹치는 주문이 있으므로 제외 건수를 단순 합산하지 않는다.
- **순매출** = 유효 주문의 `qty × unit_price` 합 (`order_items.csv`), 주문 시각이 속한 달 기준.
- **신규 고객 코호트** = 첫 *유효* 주문의 달.
- **30일 재구매** = 첫 유효 주문 시각 < t ≤ 첫 주문 시각 + 30일 에 유효 주문 1건 이상 (시각 단위, 경계 포함 방향 주의).
- **비교 대상** = 데이터 마지막 날까지 30일 관찰이 끝난 코호트만. 마지막 날은 하드코딩하지 말고 데이터에서 구한다.
- 캠페인은 `orders.campaign_code`, 가입 경로는 `members.signup_channel`, 세션 유입 경로는 `events.channel` — 서로 다른 개념이다.

공식 정의의 원문은 `input/context.md`이며, 이 문서와 다르면 그쪽을 따른다.
