"""한 달의 주문 수를 원본 행 기준과 유효 주문 기준으로 센다.

유효 주문 정의는 input/context.md를 따른다. 다음 셋을 제외한다.
  ① status가 canceled
  ② order_id가 C로 시작하는 취소 전표
  ③ 취소 전표의 ref_order_id가 가리키는 원 주문 (취소 전표가 다른 달에 있어도 제외)

사용법:
  python3 analysis/count_orders_by_month.py           # 기본값 2026-09
  python3 analysis/count_orders_by_month.py 2026-08
"""
import sys
from pathlib import Path

import pandas as pd

ORDERS = Path(__file__).resolve().parent.parent / "input" / "data" / "orders.csv"


def main(month: str) -> None:
    orders = pd.read_csv(ORDERS, dtype=str, keep_default_na=False)

    is_canceled = orders["status"] == "canceled"
    is_voucher = orders["order_id"].str.startswith("C")
    # ③은 전체 기간의 취소 전표를 기준으로 판정한다
    offset_ids = set(orders.loc[is_voucher & (orders["ref_order_id"] != ""), "ref_order_id"])
    is_offset = orders["order_id"].isin(offset_ids)
    orders["is_valid"] = ~(is_canceled | is_voucher | is_offset)

    in_month = orders["order_ts"].str.startswith(month)
    m = orders[in_month]

    print(f"[{month}] 주문 수")
    print(f"  원본 행           : {len(m):,}")
    print(f"  - canceled        : {is_canceled[in_month].sum():,}")
    print(f"  - 취소 전표(C...) : {is_voucher[in_month].sum():,}")
    print(f"  - 상쇄된 원 주문  : {is_offset[in_month].sum():,}")
    print(f"  유효 주문         : {m['is_valid'].sum():,}")
    print("  (제외 조건끼리 겹치는 주문이 있으면 제외 건수의 합과 실제 빠진 수가 다를 수 있다)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-09")
