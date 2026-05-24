"""Завдання 7. Метод Монте-Карло: кидки двох кубиків.

Імітуємо велику кількість кидків двох шестигранних кубиків, рахуємо
частоту кожної суми (2..12) і отримуємо її емпіричну ймовірність.
Порівнюємо результат з аналітичною (теоретичною) ймовірністю та
будуємо графік.

Запуск:
    python task_07.py                    # 1 000 000 кидків (за замовч.)
    python task_07.py --rolls 100000
    python task_07.py --rolls 5000000 --seed 42 --no-plot
"""

from __future__ import annotations

import argparse
import random
from collections import Counter
from typing import Dict, Tuple


SUMS = range(2, 13)

ANALYTICAL: Dict[int, float] = {
    2: 1 / 36, 3: 2 / 36, 4: 3 / 36, 5: 4 / 36, 6: 5 / 36,
    7: 6 / 36, 8: 5 / 36, 9: 4 / 36, 10: 3 / 36, 11: 2 / 36, 12: 1 / 36,
}


def simulate_rolls(rolls: int, seed: int | None = None) -> Counter[int]:
    """Виконати `rolls` кидків двох кубиків і повернути Counter сум."""
    if rolls <= 0:
        raise ValueError("Кількість кидків має бути додатньою.")
    rng = random.Random(seed)
    counts: Counter[int] = Counter()
    for _ in range(rolls):
        counts[rng.randint(1, 6) + rng.randint(1, 6)] += 1
    return counts


def empirical_probabilities(counts: Counter[int], rolls: int) -> Dict[int, float]:
    """Перетворити частоти в емпіричні ймовірності p(s) = counts[s] / rolls."""
    return {s: counts.get(s, 0) / rolls for s in SUMS}


def build_comparison_table(rolls: int, counts: Counter[int]) -> str:
    """Текстова таблиця: емпірична ймовірність vs аналітична."""
    empirical = empirical_probabilities(counts, rolls)
    lines = [
        "Сума | Кількість    | Емпірична   | Аналітична  | Δ (п.п.)",
        "-----+--------------+-------------+-------------+----------",
    ]
    for s in SUMS:
        emp = empirical[s]
        ana = ANALYTICAL[s]
        delta_pp = (emp - ana) * 100
        lines.append(
            f"{s:>4d} | {counts.get(s, 0):>12d} "
            f"| {emp * 100:>9.4f}% | {ana * 100:>9.4f}% | {delta_pp:>+7.4f}"
        )
    total_abs_error = sum(abs(empirical[s] - ANALYTICAL[s]) for s in SUMS)
    lines.append("-----+--------------+-------------+-------------+----------")
    lines.append(
        f"Загальна сумарна похибка |p_emp - p_теор|: {total_abs_error * 100:.4f} п.п."
    )
    return "\n".join(lines)


def plot_results(counts: Counter[int], rolls: int, save_path: str | None = None) -> None:
    """Намалювати порівняння емпіричних та теоретичних ймовірностей.

    matplotlib імпортуємо лазі — щоб модуль можна було використовувати
    і без графічного інтерфейсу (наприклад, у CI).
    """
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib не встановлено — графік не побудовано.")
        return

    empirical = empirical_probabilities(counts, rolls)
    sums = list(SUMS)
    emp_values = [empirical[s] * 100 for s in sums]
    ana_values = [ANALYTICAL[s] * 100 for s in sums]

    fig, ax = plt.subplots(figsize=(10, 6))
    width = 0.4
    x = [s - width / 2 for s in sums]
    ax.bar(x, emp_values, width=width, label="Монте-Карло (емпірична)",
           color="#2e75b6", edgecolor="#1f4e79")
    ax.bar([s + width / 2 for s in sums], ana_values, width=width,
           label="Аналітична", color="#a23434", edgecolor="#5c1d1d", alpha=0.85)

    ax.set_xticks(list(sums))
    ax.set_xlabel("Сума на двох кубиках")
    ax.set_ylabel("Ймовірність, %")
    ax.set_title(f"Кидки двох кубиків — Монте-Карло проти аналітики (N = {rolls:,})")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    for s, val in zip(sums, emp_values):
        ax.text(s - width / 2, val + 0.15, f"{val:.2f}", ha="center",
                fontsize=8, color="#1f4e79")

    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f"Графік збережено у {save_path}")
    plt.show()


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Метод Монте-Карло: ймовірності сум при киданні двох кубиків."
    )
    parser.add_argument(
        "-n", "--rolls", type=int, default=1_000_000,
        help="Кількість кидків (за замовч. 1 000 000).",
    )
    parser.add_argument(
        "-s", "--seed", type=int, default=None,
        help="Seed для відтворюваності (за замовч. випадковий).",
    )
    parser.add_argument(
        "--no-plot", action="store_true",
        help="Не показувати графік (лише текстова таблиця).",
    )
    parser.add_argument(
        "--save", type=str, default=None,
        help="Шлях для збереження графіка (наприклад, results.png).",
    )
    return parser.parse_args()


def _demo() -> None:
    args = _parse_args()
    print(f"=== Завдання 7. Метод Монте-Карло (N = {args.rolls:,}) ===\n")
    counts = simulate_rolls(args.rolls, seed=args.seed)
    print(build_comparison_table(args.rolls, counts))
    if not args.no_plot:
        plot_results(counts, args.rolls, save_path=args.save)


if __name__ == "__main__":
    _demo()
