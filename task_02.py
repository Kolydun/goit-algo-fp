"""Завдання 2. Фрактал «дерево Піфагора» за допомогою рекурсії.

Програма використовує модуль turtle для візуалізації фрактала.
Користувач може вказати рівень рекурсії (та, за бажанням, кут гілок і довжину
стовбура) аргументами командного рядка або інтерактивно при запуску.

Запуск:
    python task_02_pythagoras_tree.py                  # запит рівня з клавіатури
    python task_02_pythagoras_tree.py --level 9
    python task_02_pythagoras_tree.py -l 10 -a 45 --trunk 120
"""

from __future__ import annotations

import argparse
import math
import turtle


PEN_COLOR = "#a23434"


def draw_pythagoras_tree(
    t: turtle.Turtle, length: float, level: int, angle_deg: float
) -> None:
    """Рекурсивно намалювати дерево Піфагора як набір відрізків.

    На кожному кроці черепашка проходить «вперед» на довжину поточної гілки,
    а потім запускає рекурсію для лівої та правої дочірніх гілок, відхилених
    на ±angle_deg від батьківської. Після завершення викликів черепашка
    «відкочується» назад на ту саму гілку, тож після виходу з функції стан
    черепашки (позиція та курс) ідентичний тому, що був на вході — це і
    дозволяє композувати рекурсивні виклики.

    Параметри:
        t: екземпляр turtle.Turtle, яким виконуємо малювання;
        length: довжина поточної гілки;
        level: рівнів рекурсії, що лишилось (0 — база рекурсії);
        angle_deg: кут відхилення дочірніх гілок (для класичного симетричного
            дерева Піфагора — 45°; тоді коефіцієнти масштабування ліворуч і
            праворуч однакові й дорівнюють √2/2).
    """
    if level == 0:
        return

    t.forward(length)

    angle_rad = math.radians(angle_deg)
    left_length = length * math.cos(angle_rad)
    right_length = length * math.sin(angle_rad)

    t.left(angle_deg)
    draw_pythagoras_tree(t, left_length, level - 1, angle_deg)
    t.right(angle_deg)

    t.right(angle_deg)
    draw_pythagoras_tree(t, right_length, level - 1, angle_deg)
    t.left(angle_deg)

    t.penup()
    t.backward(length)
    t.pendown()


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Фрактал «дерево Піфагора» з налаштовуваним рівнем рекурсії."
    )
    parser.add_argument(
        "-l", "--level", type=int, default=None,
        help="Рівень рекурсії (ціле число >= 0). Без значення — буде запит.",
    )
    parser.add_argument(
        "-a", "--angle", type=float, default=45.0,
        help="Кут між гілками у градусах (за замовч. 45°).",
    )
    parser.add_argument(
        "-t", "--trunk", type=float, default=120.0,
        help="Довжина стовбура (першої гілки) у пікселях (за замовч. 120).",
    )
    return parser.parse_args()


def _ask_level() -> int:
    while True:
        raw = input("Введіть рівень рекурсії (ціле число >= 0): ").strip()
        try:
            value = int(raw)
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            print("Будь ласка, введіть ціле невід'ємне число.")


def main() -> None:
    args = _parse_args()
    level = args.level if args.level is not None else _ask_level()
    if level < 0:
        raise SystemExit("Рівень рекурсії має бути невід'ємним числом.")

    screen = turtle.Screen()
    screen.setup(width=900, height=900)
    screen.title(f"Дерево Піфагора — рівень {level}, кут {args.angle}°")
    screen.bgcolor("white")
    screen.tracer(0, 0)

    t = turtle.Turtle(visible=False)
    t.speed(0)
    t.pensize(1)
    t.pencolor(PEN_COLOR)

    t.penup()
    t.goto(0, -380)
    t.setheading(90)
    t.pendown()

    draw_pythagoras_tree(t, args.trunk, level, args.angle)

    screen.update()
    print("Готово. Закрийте вікно, щоб завершити роботу.")
    turtle.done()


if __name__ == "__main__":
    main()
