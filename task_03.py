"""Завдання 3. Алгоритм Дейкстри з використанням бінарної купи.

Програма:
    * визначає клас зваженого графа (адаптована для орієнтованих та
      неорієнтованих графів реалізація на основі списків суміжності);
    * реалізує алгоритм Дейкстри з використанням бінарної min-купи
      (модуль heapq з стандартної бібліотеки) для оптимізації вибору
      наступної вершини;
    * обчислює найкоротші відстані та шляхи від заданої початкової
      вершини до всіх інших вершин графа.

Складність алгоритму: O((V + E) · log V) за рахунок використання бінарної купи.
"""

from __future__ import annotations

import heapq
from typing import Dict, Hashable, Iterable, List, Optional, Tuple


Vertex = Hashable
Edge = Tuple[Vertex, Vertex, float]


class WeightedGraph:
    """Зважений граф, поданий списками суміжності.

    Кожна вершина зберігає словник {сусідня_вершина: вага_ребра}.
    Допустимі лише невід'ємні ваги — це обмеження алгоритму Дейкстри.
    """

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self._adj: Dict[Vertex, Dict[Vertex, float]] = {}

    def add_vertex(self, vertex: Vertex) -> None:
        self._adj.setdefault(vertex, {})

    def add_edge(self, u: Vertex, v: Vertex, weight: float) -> None:
        if weight < 0:
            raise ValueError(
                "Алгоритм Дейкстри не підтримує від'ємних ваг ребер."
            )
        self.add_vertex(u)
        self.add_vertex(v)
        self._adj[u][v] = weight
        if not self.directed:
            self._adj[v][u] = weight

    def add_edges(self, edges: Iterable[Edge]) -> None:
        for u, v, w in edges:
            self.add_edge(u, v, w)

    @property
    def vertices(self) -> List[Vertex]:
        return list(self._adj)

    def neighbors(self, vertex: Vertex) -> Dict[Vertex, float]:
        return self._adj[vertex]

    def __contains__(self, vertex: Vertex) -> bool:
        return vertex in self._adj

    def __repr__(self) -> str:
        kind = "orgraph" if self.directed else "graph"
        lines = [f"<{kind} V={len(self._adj)}>"]
        for u, nbrs in self._adj.items():
            edges = ", ".join(f"{v}({w})" for v, w in nbrs.items())
            lines.append(f"  {u}: {edges}")
        return "\n".join(lines)


def dijkstra(
    graph: WeightedGraph, source: Vertex
) -> Tuple[Dict[Vertex, float], Dict[Vertex, Optional[Vertex]]]:
    """Знайти найкоротші шляхи від `source` до решти вершин графа.

    Реалізація використовує бінарну min-купу (heapq) для швидкого
    отримання вершини з мінімальною поточною оцінкою відстані. Замість
    операції `decrease_key` (якої немає в heapq) застосовується ідіома
    «lazy deletion»: ми просто додаємо нові записи з меншою відстанню,
    а застарілі ігноруємо за умовою `if current_dist > distances[u]`.

    Повертає:
        distances: словник {вершина: найкоротша_відстань_від_source};
        predecessors: словник {вершина: попередня_у_оптимальному_шляху}.
    """
    if source not in graph:
        raise ValueError(f"Вершина {source!r} відсутня у графі.")

    distances: Dict[Vertex, float] = {v: math_inf for v in graph.vertices}
    predecessors: Dict[Vertex, Optional[Vertex]] = {v: None for v in graph.vertices}
    distances[source] = 0.0

    heap: List[Tuple[float, Vertex]] = [(0.0, source)]
    visited: set[Vertex] = set()

    while heap:
        current_dist, u = heapq.heappop(heap)
        if u in visited:
            continue
        if current_dist > distances[u]:
            continue
        visited.add(u)

        for v, weight in graph.neighbors(u).items():
            if v in visited:
                continue
            new_dist = current_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                predecessors[v] = u
                heapq.heappush(heap, (new_dist, v))

    return distances, predecessors


def reconstruct_path(
    predecessors: Dict[Vertex, Optional[Vertex]],
    source: Vertex,
    target: Vertex,
) -> List[Vertex]:
    """Відновити шлях від `source` до `target` за словником попередників.

    Повертає порожній список, якщо `target` недосяжна із `source`.
    """
    path: List[Vertex] = []
    current: Optional[Vertex] = target
    while current is not None:
        path.append(current)
        if current == source:
            break
        current = predecessors.get(current)
    if not path or path[-1] != source:
        return []
    path.reverse()
    return path


math_inf = float("inf")


def _demo() -> None:
    print("=== Завдання 3. Алгоритм Дейкстри (бінарна купа) ===\n")

    graph = WeightedGraph(directed=False)
    graph.add_edges([
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "C", 5),
        ("B", "D", 10),
        ("C", "E", 3),
        ("E", "D", 4),
        ("D", "F", 11),
        ("E", "F", 7),
        ("F", "G", 2),
        ("D", "G", 1),
    ])

    print("Структура графа (неорієнтований, зважений):")
    print(graph)

    source = "A"
    distances, predecessors = dijkstra(graph, source)

    print(f"\nНайкоротші відстані від вершини {source!r}:")
    for v in sorted(distances):
        dist = distances[v]
        dist_str = "∞" if dist == math_inf else f"{dist:g}"
        print(f"  {source} -> {v}: {dist_str}")

    print(f"\nНайкоротші шляхи від вершини {source!r}:")
    for v in sorted(distances):
        if v == source:
            continue
        if distances[v] == math_inf:
            print(f"  {source} -> {v}: шлях відсутній")
            continue
        path = reconstruct_path(predecessors, source, v)
        print(f"  {source} -> {v}: {' -> '.join(path)}  (довжина {distances[v]:g})")


if __name__ == "__main__":
    _demo()
