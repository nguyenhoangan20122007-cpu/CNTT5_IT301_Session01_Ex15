"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""

from itertools import groupby


def _ordered_codes(buyers):
    """Chuẩn hóa và sắp xếp mã trên một danh sách mới."""
    return sorted("".join(buyer.split()).upper() for buyer in buyers)


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    ordered_codes = _ordered_codes(buyers)
    result = []
    # Gọi count() một lần cho mỗi mã khác nhau. Mỗi lần vẫn quét cả danh sách.
    for code, _ in groupby(ordered_codes):
        if ordered_codes.count(code) >= min_orders:
            result.append(code)
    return result


def loyal_customers_fast(buyers, min_orders):
    """Đếm từng nhóm mã liên tiếp sau khi sắp xếp, trong O(n log n) thời gian."""
    ordered_codes = _ordered_codes(buyers)
    result = []
    # Các nhóm không chồng lấp nên bước đếm chỉ duyệt mỗi mã một lần.
    for code, orders in groupby(ordered_codes):
        if sum(1 for _ in orders) >= min_orders:
            result.append(code)
    return result


if __name__ == "__main__":
    import sys
    from time import perf_counter

    cases = [
        ("Đúng ngưỡng", ["KH01"], 1, ["KH01"]),
        ("Chuẩn hóa mã trả về", [" kh03 ", " kh03 "], 1, ["KH03"]),
        ("Thứ tự mã", ["KH09", "KH02", "KH09", "KH02"], 1, ["KH02", "KH09"]),
        ("Gộp các cách viết", ["KH03", " kh03 ", "kh03"], 2, ["KH03"]),
        ("Nhiều khách và mã chưa chuẩn", ["kh09 ", "KH02", " KH02", "KH09", "kh09", "KH07"], 2, ["KH02", "KH09"]),
        ("Không khách nào đạt ngưỡng", ["KH04", "KH05", "KH05"], 3, []),
        ("Danh sách rỗng", [], 2, []),
    ]
    algorithms = (loyal_customers, loyal_customers_fast)
    for label, buyers, min_orders, expected in cases:
        original = buyers.copy()
        print(f"{label} | {buyers!r} | ngưỡng {min_orders} | dự đoán {expected!r}")
        for algorithm in algorithms:
            actual = algorithm(buyers, min_orders)
            print(f"{algorithm.__name__}: {actual!r} | khớp: {actual == expected}")
            assert actual == expected and buyers == original

    if "--benchmark" in sys.argv:
        expected = [f"KH{number:05d}" for number in range(1, 25_001)]
        buyers = expected[::-1] * 2
        original = buyers.copy()
        print("50.000 đơn | ngưỡng 2 | dự đoán 25.000 mã, từ KH00001 đến KH25000", flush=True)
        for algorithm in algorithms:
            start = perf_counter()
            actual = algorithm(buyers, 2)
            elapsed = perf_counter() - start
            print(f"{algorithm.__name__}: {len(actual)} mã | khớp: {actual == expected} | {elapsed:.6f} giây")
            assert actual == expected and buyers == original
