"""Завдання 5. Візуалізація обходу бінарного дерева (DFS та BFS).

Програма використовує побудову дерева з завдання 4 (модуль task_04),
але обходи реалізовано **ітеративно**: DFS — через стек (list як LIFO),
BFS — через чергу (collections.deque як FIFO). Жодних рекурсивних викликів.

Кожен вузол отримує унікальний колір з градієнта «від темного до світлого»
у форматі #RRGGBB залежно від порядку його відвідування. Колір тексту
підбирається автоматично (білий на темному фоні, чорний на світлому) —
щоб мітки лишались читабельними по всьому діапазону градієнта.
"""

from __future__ import annotations

import heapq
from collections import deque
from typing import Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import networkx as nx

from task_04 import Node, add_edges, build_tree_from_heap


DARK_RGB: Tuple[int, int, int] = (10, 39, 64)
LIGHT_RGB: Tuple[int, int, int] = (155, 205, 236)


def dfs_iterative(root: Optional[Node]) -> List[Node]:
    """Pre-order DFS обхід дерева **через стек** (без рекурсії).

    Щоб порядок виходив pre-order (корінь → ліве → праве), на стек
    спочатку кладемо правого нащадка, а вже потім лівого — тоді з
    вершини стека першим знімемо саме лівого.
    """
    if root is None:
        return []

    order: List[Node] = []
    stack: List[Node] = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return order


def bfs_iterative(root: Optional[Node]) -> List[Node]:
    """Рівневий BFS обхід дерева **через чергу** (без рекурсії)."""
    if root is None:
        return []

    order: List[Node] = []
    queue: deque[Node] = deque([root])
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return order


def gradient_color(index: int, total: int) -> str:
    """Згенерувати hex-колір (#RRGGBB) як точку на градієнті dark → light.

    Лінійна інтерполяція в RGB-просторі між DARK_RGB і LIGHT_RGB; index=0 →
    найтемніший, index=total-1 → найсвітліший.
    """
    ratio = 0.0 if total <= 1 else index / (total - 1)
    r = round(DARK_RGB[0] + (LIGHT_RGB[0] - DARK_RGB[0]) * ratio)
    g = round(DARK_RGB[1] + (LIGHT_RGB[1] - DARK_RGB[1]) * ratio)
    b = round(DARK_RGB[2] + (LIGHT_RGB[2] - DARK_RGB[2]) * ratio)
    return f"#{r:02X}{g:02X}{b:02X}"


def _text_color_for(bg_hex: str) -> str:
    """Підібрати колір тексту (білий / чорний) для контрастного фону."""
    r = int(bg_hex[1:3], 16)
    g = int(bg_hex[3:5], 16)
    b = int(bg_hex[5:7], 16)
    luminance = 0.299 * r + 0.587 * g + 0.114 * b
    return "white" if luminance < 140 else "black"


def visualize_traversal(root: Optional[Node], order: List[Node], title: str) -> None:
    """Намалювати дерево, забарвивши вузли градієнтом за порядком обходу."""
    if root is None:
        print("Дерево порожнє — нічого візуалізувати.")
        return

    total = len(order)
    color_by_id: Dict[str, str] = {}
    visit_idx: Dict[str, int] = {}
    for i, node in enumerate(order):
        color_by_id[node.id] = gradient_color(i, total)
        visit_idx[node.id] = i + 1

    tree = nx.DiGraph()
    pos: Dict[str, Tuple[float, float]] = {root.id: (0.0, 0.0)}
    add_edges(tree, root, pos)

    node_ids = list(tree.nodes)
    colors = [color_by_id.get(nid, "#cccccc") for nid in node_ids]
    labels = {
        nid: f"{tree.nodes[nid]['label']}\n#{visit_idx.get(nid, '?')}"
        for nid in node_ids
    }

    plt.figure(figsize=(11, 7))
    plt.title(title)
    nx.draw_networkx_edges(tree, pos=pos, arrows=False, edge_color="#555555")
    nx.draw_networkx_nodes(
        tree, pos=pos, nodelist=node_ids, node_size=2500,
        node_color=colors, edgecolors="#1f4e79", linewidths=1.5,
    )
    for nid in node_ids:
        nx.draw_networkx_labels(
            tree, pos=pos, labels={nid: labels[nid]},
            font_size=10, font_weight="bold",
            font_color=_text_color_for(color_by_id.get(nid, "#cccccc")),
        )
    plt.axis("off")
    plt.show()


def _demo() -> None:
    print("=== Завдання 5. Візуалізація обходу бінарного дерева ===\n")

    values = [4, 10, 3, 5, 1, 8, 7, 12, 0, 9, 2]
    heap = list(values)
    heapq.heapify(heap)
    print(f"Бінарна купа: {heap}")

    root = build_tree_from_heap(heap)

    dfs_order = dfs_iterative(root)
    print(f"DFS (стек):   {[n.val for n in dfs_order]}")

    bfs_order = bfs_iterative(root)
    print(f"BFS (черга):  {[n.val for n in bfs_order]}")

    visualize_traversal(root, dfs_order, title="DFS — обхід у глибину (через стек)")
    visualize_traversal(root, bfs_order, title="BFS — обхід у ширину (через чергу)")


if __name__ == "__main__":
    _demo()
