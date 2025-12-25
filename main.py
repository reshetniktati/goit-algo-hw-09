from __future__ import annotations

from timeit import timeit
from typing import Dict, List

COINS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Greedy: завжди беремо найбільший доступний номінал.
    Повертає dict {coin: count} тільки для використаних монет.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")

    result: Dict[int, int] = {}
    remaining = amount

    for coin in sorted(coins, reverse=True):
        if remaining == 0:
            break
        count, remaining = divmod(remaining, coin)
        if count:
            result[coin] = count

    return result


def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Dynamic programming: мінімізує кількість монет.
    dp[s] = мін. кількість монет для суми s
    parent[s] = монета, яку взяли останньою для оптимального розкладу суми s
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount == 0:
        return {}

    coins = sorted(coins)  # для стабільного відновлення

    INF = 10**18
    dp = [0] + [INF] * amount
    parent = [-1] * (amount + 1)

    for s in range(1, amount + 1):
        best = INF
        best_coin = -1
        for c in coins:
            if c > s:
                break
            cand = dp[s - c] + 1
            if cand < best:
                best = cand
                best_coin = c
        dp[s] = best
        parent[s] = best_coin

    if parent[amount] == -1:
        # теоретично не станеться, бо є монета 1
        return {}

    # відновлюємо відповідь
    res: Dict[int, int] = {}
    s = amount
    while s > 0:
        c = parent[s]
        if c == -1:
            break
        res[c] = res.get(c, 0) + 1
        s -= c

    return res


def _benchmark() -> None:
    test_amounts = [113, 1_000, 10_000, 100_000, 500_000]
    repeats = 5

    print("Coins:", COINS)
    print("Repeats:", repeats)
    print()

    for a in test_amounts:
        tg = timeit(lambda: find_coins_greedy(a), number=repeats)
        td = timeit(lambda: find_min_coins(a), number=repeats)

        print(f"amount={a:<7} greedy={tg:.6f}s  dp={td:.6f}s  ratio(dp/greedy)={td/tg:.1f}x")


if __name__ == "__main__":
    # приклад з умови
    amount = 113
    print("Greedy:", find_coins_greedy(amount))
    print("DP:", find_min_coins(amount))
    print()

    _benchmark()
