"""Tính giá khuyến mãi theo công thức hậu tố của bộ phận marketing Tiki."""

import re


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 225000 thành "225.000"."""
    sign = "-" if amount < 0 else ""
    return sign + f"{abs(amount):,}".replace(",", ".")


OPS = "+-*/"


def evaluate(formula):
    """Giá trị số nguyên của công thức hậu tố; công thức sai báo ValueError với thông báo đúng đặc tả."""
    tokens = formula.split()
    if not tokens:
        raise ValueError("Công thức rỗng")

    stack = []
    for token in tokens:
        if re.fullmatch(r"-?[0-9]+", token):
            stack.append(int(token))
            continue
        if token not in OPS or len(token) != 1:
            raise ValueError(f"Ký hiệu không hợp lệ: {token}")
        if len(stack) < 2:
            raise ValueError(f"Thiếu số cho phép tính {token}")

        right = stack.pop()
        left = stack.pop()
        if token == "+":
            result = left + right
        elif token == "-":
            result = left - right
        elif token == "*":
            result = left * right
        else:
            if right == 0:
                raise ValueError("Chia cho 0")
            result = left // right
        stack.append(result)

    if len(stack) != 1:
        raise ValueError("Thừa số, công thức chưa hoàn chỉnh")
    return stack.pop()


def price_message(formula):
    """Dòng hiển thị cho người duyệt khuyến mãi."""
    try:
        amount = evaluate(formula)
    except ValueError as error:
        return f"Lỗi công thức: {error}"
    return f"Giá: {money(amount)}đ"


if __name__ == "__main__":
    for formula in ("120000 2 * 15000 -", "500000 500000 10 * 100 / -", "  99000   ",
                    "120000 * 2", "120000 2 3 *", "100000 0 /", "120000 2 x", "", "5000 8000 -"):
        print(f"{formula!r:32} -> {price_message(formula)}")
