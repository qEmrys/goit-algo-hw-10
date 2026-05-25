import random
import scipy.integrate as spi

def f(x):
    return x**2

def monte_carlo_integration(func, a, b, n):
    count = 0
    for _ in range(n):
        x = random.uniform(a, b)
        y = random.uniform(0, func(b))
        if y <= func(x):
            count += 1
    return (count / n) * (b - a) * func(b)


if __name__ == "__main__":
    a, b = 0, 2
    n = 100000

    mc_result = monte_carlo_integration(f, a, b, n)
    scipy_result, _ = spi.quad(f, a, b)

    print(f"Монте-Карло Інтеграція Результат: {mc_result:.4f}")
    print(f"Scipy Інтеграція Результат: {scipy_result:.4f}")
    print(f"Різниця: {abs(mc_result - scipy_result):.4f}")
