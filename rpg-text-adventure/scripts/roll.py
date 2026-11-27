#!/usr/bin/env python3
"""文字冒险掷骰工具（只用标准库）。

用法示例：
    python3 roll.py 1d20+3
    python3 roll.py 1d20+3 --dc 15          # 附带判定结果与分级
    python3 roll.py 1d20+2 adv --dc 12      # 优势（2d20 取高）
    python3 roll.py 1d20 dis                # 劣势（2d20 取低）
    python3 roll.py 2d6+1 1d4               # 一次掷多组
    python3 roll.py 4d6kh3                  # 4d6 取最高 3 个
    python3 roll.py d100 --skill 45         # d100 规则：≤45 成功，并给出困难/极难等级

支持的表达式：[N]dM[khK|klK][+/-X]，以及 d% / d100。
输出为一行一个结果，可直接放进检定行。
"""

from __future__ import annotations

import argparse
import re
import secrets
import sys

EXPR = re.compile(
    r"^(?P<n>\d*)d(?P<m>\d+|%)(?:(?P<keep>k[hl])(?P<k>\d+))?(?P<mod>(?:[+-]\d+)*)$",
    re.IGNORECASE,
)


def roll_die(sides: int) -> int:
    return secrets.randbelow(sides) + 1


def parse(expr: str):
    match = EXPR.match(expr.replace(" ", ""))
    if not match:
        raise ValueError(f"无法识别的表达式：{expr}")
    n = int(match["n"] or 1)
    sides = 100 if match["m"] == "%" else int(match["m"])
    if not (1 <= n <= 100) or not (2 <= sides <= 1000):
        raise ValueError(f"骰子数量或面数超出范围：{expr}")
    keep = match["keep"].lower() if match["keep"] else None
    k = int(match["k"]) if match["k"] else None
    if keep and not (1 <= k <= n):
        raise ValueError(f"保留数量必须在 1 到 {n} 之间：{expr}")
    mod = sum(int(x) for x in re.findall(r"[+-]\d+", match["mod"] or ""))
    return n, sides, keep, k, mod


def fmt_mod(mod: int) -> str:
    return f"{mod:+d}" if mod else ""


def roll_expr(expr: str, mode: str | None, dc: int | None, skill: int | None) -> str:
    n, sides, keep, k, mod = parse(expr)
    label = expr

    # 优势 / 劣势只作用于单个 d20
    if mode and n == 1 and sides == 20 and not keep:
        a, b = roll_die(20), roll_die(20)
        kept = max(a, b) if mode == "adv" else min(a, b)
        natural = kept
        total = kept + mod
        tag = "优势" if mode == "adv" else "劣势"
        detail = f"{label} {tag} d20({a}, {b})→{kept}{fmt_mod(mod)} = {total}"
    else:
        rolls = [roll_die(sides) for _ in range(n)]
        if keep:
            ordered = sorted(rolls, reverse=(keep == "kh"))
            kept_rolls = ordered[:k]
            subtotal = sum(kept_rolls)
            detail_rolls = f"{rolls} 取{'高' if keep == 'kh' else '低'}{k} {kept_rolls}"
        else:
            subtotal = sum(rolls)
            detail_rolls = f"{rolls}"
        total = subtotal + mod
        natural = rolls[0] if n == 1 else None
        detail = f"{label} {detail_rolls}{fmt_mod(mod)} = {total}"

    # d20 对 DC 的结果分级
    if dc is not None and sides == 20:
        if natural == 20:
            grade = "大成功"
        elif natural == 1:
            grade = "大失败"
        elif total >= dc:
            grade = "成功"
        elif dc - total <= 3:
            grade = "有代价的成功"
        else:
            grade = "失败"
        detail += f" vs DC {dc} → {grade}"
    elif dc is not None:
        detail += f" vs {dc} → {'达到' if total >= dc else '未达到'}"

    # d100 技能检定
    if skill is not None and sides == 100 and n == 1:
        if total == 1:
            grade = "大成功"
        elif total == 100 or (skill < 50 and total >= 96):
            grade = "大失败"
        elif total <= skill // 5:
            grade = "极难成功"
        elif total <= skill // 2:
            grade = "困难成功"
        elif total <= skill:
            grade = "成功"
        else:
            grade = "失败"
        detail += f" vs 技能 {skill} → {grade}"

    return detail


def main() -> int:
    parser = argparse.ArgumentParser(description="文字冒险掷骰工具")
    parser.add_argument("exprs", nargs="+", help="骰子表达式，可附 adv / dis")
    parser.add_argument("--dc", type=int, help="难度，给出 d20 检定的结果分级")
    parser.add_argument("--skill", type=int, help="d100 规则下的技能值")
    args = parser.parse_args()

    mode = None
    exprs = []
    for token in args.exprs:
        low = token.lower()
        if low in ("adv", "优势"):
            mode = "adv"
        elif low in ("dis", "劣势"):
            mode = "dis"
        else:
            exprs.append(token)

    if not exprs:
        parser.error("至少需要一个骰子表达式")

    try:
        for expr in exprs:
            print(roll_expr(expr, mode, args.dc, args.skill))
    except ValueError as err:
        print(f"错误：{err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
