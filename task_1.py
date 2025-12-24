from timeit import timeit

COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount, coins=COINS):
    # Жадібний алгоритм: беремо найбільші монети першими.
    
    if amount < 0:
        raise ValueError("amount must be >= 0")

    result = {}
    remaining = amount

    for coin in coins:
        if remaining == 0:
            break
        count = remaining // coin
        if count:
            result[coin] = count
            remaining -= coin * count

    return result


def find_min_coins(amount, coins=COINS):
    # Динамічне програмування: мінімізує кількість монет.
    if amount < 0:
        raise ValueError("amount must be >= 0")
    if amount == 0:
        return {}

    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    prev = [-1] * (amount + 1)

    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x and dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
                prev[x] = coin

    if dp[amount] == float("inf"):
        return {}

    result = {}
    cur = amount
    while cur > 0:
        coin = prev[cur]
        result[coin] = result.get(coin, 0) + 1
        cur -= coin

    return result


def _benchmark(amounts, repeats=2000):
    print("=== Correctness check ===")
    test_amount = 113
    print("Greedy:", find_coins_greedy(test_amount))
    print("DP    :", find_min_coins(test_amount))
    print()

    print("=== Time comparison (seconds) ===")
    print(f"{'Amount':>10} | {'Greedy':>12} | {'DP':>12}")
    print("-" * 40)

    for a in amounts:
        t_greedy = timeit(lambda: find_coins_greedy(a), number=repeats)
        # DP значно важчий → менше повторів для великих сум
        dp_repeats = max(1, repeats // 50)
        t_dp = timeit(lambda: find_min_coins(a), number=dp_repeats)

        print(f"{a:>10} | {t_greedy:>12.6f} | {t_dp:>12.6f}")


if __name__ == "__main__":
    # Тест виконання
    amounts_to_test = [15, 60, 113, 129, 130, 200, 500, 999, 1005]
    _benchmark(amounts_to_test)
