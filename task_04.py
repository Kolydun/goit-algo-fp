"""Завдання 4. Візуалізація бінарної купи.

Програма будує з масивного представлення бінарної купи відповідне
бінарне дерево (за класичними правилами: для індексу i дочірні
елементи мають індекси 2i+1 та 2i+2) і малює його за допомогою
networkx та matplotlib. Базовий код для побудови дерева з умови
завдання залишено майже без змін; додано:

    * функцію build_tree_from_heap для конверсії масиву купи у дерево;
    * функцію draw_heap для зручного запуску візуалізації;
    * фарбування вузлів градієнтом за рівнем (наочно показує глибину).
"""

from __future__ import annotations

import heapq
import uuid
from typing import List, Optional, Sequence

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    """Вузол бінарного дерева (як у прикладі з умови завдання)."""

    def __init__(self, key, color: str = "skyblue") -> None:
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_tree_from_heap(heap: Sequence) -> Optional[Node]:
    """Побудувати бінарне дерево з масиву-представлення бінарної купи.

    У класичному масивному представленні купи:
        * корінь зберігається в індексі 0;
        * для вузла з індексом i дочірні мають індекси 2i+1 (лівий) і 2i+2 (правий).
    """
    if not heap:
        return None

    nodes: List[Node] = [Node(value) for value in heap]
    n = len(nodes)
    for i in range(n):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        if left_idx < n:
            nodes[i].left = nodes[left_idx]
        if right_idx < n:
            nodes[i].right = nodes[right_idx]
    return nodes[0]


def add_edges(graph: nx.DiGraph, node: Optional[Node], pos: dict,
              x: float = 0.0, y: float = 0.0, layer: int = 1) -> nx.DiGraph:
    """Рекурсивно додати вузли та ребра до nx-графа і обчислити їх координати.

    Координати розраховуються так, щоб діти симетрично розходились наліво
    і направо від батька, причому з кожним рівнем зміщення зменшується
    у 2 рази — це гарантує, що піддерева не накладатимуться візуально.
    """
    if node is None:
        return graph

    graph.add_node(node.id, color=node.color, label=node.val)

    if node.left is not None:
        graph.add_edge(node.id, node.left.id)
        lx = x - 1 / 2 ** layer
        pos[node.left.id] = (lx, y - 1)
        add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)

    if node.right is not None:
        graph.add_edge(node.id, node.right.id)
        rx = x + 1 / 2 ** layer
        pos[node.right.id] = (rx, y - 1)
        add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)

    return graph


def _colorize_by_depth(node: Optional[Node], depth: int = 0,
                       palette: Optional[List[str]] = None) -> None:
    """Покрасити вузли градієнтом залежно від глибини — наочно показує рівні."""
    if node is None:
        return
    if palette is None:
        palette = [
            "#1f4e79", "#2e75b6", "#5b9bd5", "#9dc3e6",
            "#bdd7ee", "#deebf7", "#eef6fb",
        ]
    node.color = palette[min(depth, len(palette) - 1)]
    _colorize_by_depth(node.left, depth + 1, palette)
    _colorize_by_depth(node.right, depth + 1, palette)


def draw_heap(heap: Sequence, title: str = "Бінарна купа",
              color_by_depth: bool = True) -> None:
    """Візуалізувати бінарну купу, передану у вигляді масиву."""
    root = build_tree_from_heap(heap)
    if root is None:
        print("Купа порожня — нічого візуалізувати.")
        return

    if color_by_depth:
        _colorize_by_depth(root)

    tree = nx.DiGraph()
    pos = {root.id: (0.0, 0.0)}
    add_edges(tree, root, pos)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2200,
        node_color=colors,
        font_size=12,
        font_weight="bold",
        edgecolors="#1f4e79",
        linewidths=1.5,
    )
    plt.show()


def _demo() -> None:
    print("=== Завдання 4. Візуалізація бінарної купи ===\n")

    values = [4, 10, 3, 5, 1, 8, 7, 12, 0, 9, 2]

    min_heap = list(values)
    heapq.heapify(min_heap)
    print(f"Вихідний масив:       {values}")
    print(f"Min-heap (heapq):     {min_heap}")
    draw_heap(min_heap, title="Min-heap (бінарна min-купа)")

    negated = [-x for x in values]
    heapq.heapify(negated)
    max_heap = [-x for x in negated]
    print(f"Max-heap (через -):   {max_heap}")
    draw_heap(max_heap, title="Max-heap (бінарна max-купа)")


if __name__ == "__main__":
    _demo()
