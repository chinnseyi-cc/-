"""
debug_demo.py
VS Codeでデバッグ練習するためのサンプル。

使い方:
1) このファイルをVS Codeで開く
2) 30行目あたりの `# BREAKPOINT HERE` にブレークポイントを置く
3) 「実行とデバッグ」→「Python: Current File」で開始
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class Item:
    name: str
    price: int
    qty: int


def calc_subtotal(items: List[Item]) -> int:
    subtotal = 0
    for it in items:
        line_total = it.price * it.qty
        subtotal += line_total
    return subtotal


def calc_discount(subtotal: int, member: bool) -> int:
    # 例: 会員なら10%引き、ただし上限は500円
    if not member:
        return 0
    discount = int(subtotal * 0.10)
    return min(discount, 500)


def calc_tax(amount: int, rate: float = 0.10) -> int:
    # 消費税: 四捨五入して整数に
    return int(round(amount * rate))


def summarize(items: List[Item]) -> Dict[str, int]:
    summary: Dict[str, int] = {}
    for it in items:
        summary[it.name] = summary.get(it.name, 0) + it.qty
    return summary


def checkout(items: List[Item], member: bool) -> Tuple[int, int, int, int]:
    subtotal = calc_subtotal(items)
    discount = calc_discount(subtotal, member)
    taxed_base = subtotal - discount
    # BREAKPOINT HERE（ここにブレークポイント置くと変数が追いやすい）
    tax = calc_tax(taxed_base)
    total = taxed_base + tax
    return subtotal, discount, tax, total


def main() -> None:
    cart = [
        Item("Coffee", 280, 2),
        Item("Sandwich", 420, 1),
        Item("Cookie", 150, 3),
    ]
    member = True

    summary = summarize(cart)
    print("Summary:", summary)

    subtotal, discount, tax, total = checkout(cart, member)
    print(f"Subtotal: {subtotal}")
    print(f"Discount: {discount}")
    print(f"Tax: {tax}")
    print(f"Total: {total}")

    # 追加のデバッグ練習: 意図的に例外を起こしてスタックトレースを見る
    # ここにもブレークポイント置いてみてください
    divisor = 0
    _ = total // divisor  # ZeroDivisionError


if __name__ == "__main__":
    main()
