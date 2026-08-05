import math


def psi(old_values, new_values):
    if len(old_values) == 0 or len(new_values) == 0:
        raise ValueError("empty list")

    buckets = 5
    low = min(old_values)
    high = max(old_values)
    step = (high - low) / buckets if high != low else 1
    total = 0

    for i in range(buckets):
        a = low + i * step
        b = a + step
        old_count = sum(1 for x in old_values if a <= x < b or (i == buckets - 1 and x == high))
        new_count = sum(1 for x in new_values if a <= x < b or (i == buckets - 1 and x == high))
        old_pct = max(old_count / len(old_values), 0.001)
        new_pct = max(new_count / len(new_values), 0.001)
        total += (new_pct - old_pct) * math.log(new_pct / old_pct)

    return total


if __name__ == "__main__":
    print(f"normal window psi: {psi([7, 8, 8, 9, 10], [8, 8, 9, 9, 10]):.3f}")
    print(f"changed window psi: {psi([7, 8, 8, 9, 10], [25, 28, 30, 31, 35]):.3f}")
