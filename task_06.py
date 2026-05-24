"""Завдання 6. Жадібний алгоритм та динамічне програмування.

Задача: маючи словник страв із вартістю та калорійністю, вибрати такий
набір страв, який максимізує сумарну калорійність і не перевищує бюджет.

Реалізовано два підходи:

    * greedy_algorithm — жадібний: сортує страви за спаданням відношення
      калорій до вартості та послідовно бере ті, що ще «влазять» у бюджет.
      Швидко, але дає лише наближене рішення (може пропустити оптимум).

    * dynamic_programming — точний розв'язок задачі 0/1-knapsack методом
      динамічного програмування. Складність O(n * budget), гарантовано
      повертає набір з максимально можливою калорійністю.
"""

from __future__ import annotations

from typing import Dict, List, Tuple


Items = Dict[str, Dict[str, int]]


DEFAULT_ITEMS: Items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: Items, budget: int) -> Tuple[List[str], int, int]:
    """Жадібний вибір страв за максимальним співвідношенням калорій / вартість.

    Алгоритм:
        1. Сортуємо страви за спаданням відношення calories / cost.
        2. Послідовно беремо ту, що ще влазить у залишок бюджету.

    Повертає:
        names: список вибраних страв у порядку додавання;
        total_cost: сумарна витрачена вартість;
        total_calories: сумарна калорійність вибору.
    """
    if budget < 0:
        raise ValueError("Бюджет не може бути від'ємним.")

    ranked = sorted(
        items.items(),
        key=lambda kv: kv[1]["calories"] / kv[1]["cost"],
        reverse=True,
    )

    chosen: List[str] = []
    total_cost = 0
    total_calories = 0
    for name, info in ranked:
        if total_cost + info["cost"] <= budget:
            chosen.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return chosen, total_cost, total_calories


def dynamic_programming(items: Items, budget: int) -> Tuple[List[str], int, int]:
    """Точний розв'язок задачі вибору (0/1-knapsack) методом ДП.

    Будуємо таблицю dp[i][b] — максимальна калорійність, якої можна досягти,
    використовуючи перші i страв при бюджеті b. Рекурентне співвідношення:

        dp[i][b] = max(
            dp[i-1][b],                                         # не беремо i-у страву
            dp[i-1][b - cost_i] + calories_i  якщо cost_i ≤ b   # беремо її
        )

    Відновлення набору страв виконується зворотним проходом по таблиці.

    Складність: O(n · budget) за часом і пам'яттю.
    """
    if budget < 0:
        raise ValueError("Бюджет не може бути від'ємним.")

    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost = items[names[i - 1]]["cost"]
        calories = items[names[i - 1]]["calories"]
        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]
            if cost <= b:
                candidate = dp[i - 1][b - cost] + calories
                if candidate > dp[i][b]:
                    dp[i][b] = candidate

    chosen: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= items[name]["cost"]
    chosen.reverse()

    total_cost = sum(items[name]["cost"] for name in chosen)
    total_calories = dp[n][budget]

    return chosen, total_cost, total_calories


def _print_result(label: str, result: Tuple[List[str], int, int], budget: int) -> None:
    chosen, cost, calories = result
    print(f"\n{label}:")
    print(f"  Вибрані страви : {chosen}")
    print(f"  Сумарна вартість: {cost} / {budget}")
    print(f"  Сумарна калорійність: {calories}")


def _demo() -> None:
    print("=== Завдання 6. Жадібний vs Динамічне програмування ===")
    print("\nСтрави:")
    for name, info in DEFAULT_ITEMS.items():
        ratio = info["calories"] / info["cost"]
        print(f"  {name:10s} cost={info['cost']:3d}  calories={info['calories']:3d}"
              f"  cal/cost={ratio:.2f}")

    for budget in (40, 60, 100, 200):
        print(f"\n--- Бюджет: {budget} ---")
        _print_result("Greedy", greedy_algorithm(DEFAULT_ITEMS, budget), budget)
        _print_result("Dynamic programming", dynamic_programming(DEFAULT_ITEMS, budget), budget)


if __name__ == "__main__":
    _demo()
