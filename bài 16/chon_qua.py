"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""

from functools import lru_cache
def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


@lru_cache(maxsize=None)
def _choose_memo(n, k):
    """Đệ quy có ghi nhớ theo cặp (n, k) để tránh tính lại bài toán con."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return _choose_memo(n - 1, k - 1) + _choose_memo(n - 1, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    return _choose_memo(n, k)


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    total_ways = choose_count_v2(n, k)
    return f"Có {total_ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
