import timeit

COINS = [50, 25, 10, 5, 1]


def find_coins_greedy(amount):
    result = {}
    for coin in COINS:
        if amount >= coin:
            result[coin] = amount // coin
            amount %= coin
    return result


def find_min_coins(amount):
    dp = [0] + [float('inf')] * amount
    coin_used = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    result = {}
    while amount > 0:
        coin = coin_used[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin
    return result


if __name__ == "__main__":
    amount = 113
    print(f"Жадібний:  {find_coins_greedy(amount)}")
    print(f"Динамічне: {find_min_coins(amount)}")

    for amount in [113, 10000, 100000]:
        t_greedy = timeit.timeit(lambda a=amount: find_coins_greedy(a), number=1000) / 1000
        t_dp     = timeit.timeit(lambda a=amount: find_min_coins(a),    number=10) / 10
        print(f"\nСума: {amount}")
        print(f"  Жадібний: {t_greedy:.7f} с")
        print(f"  ДП:       {t_dp:.7f} с")
