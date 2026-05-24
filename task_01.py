"""Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком.

Реалізовано клас однозв'язного списку та функції:
    * reverse — реверсування списку шляхом перевизначення посилань між вузлами;
    * merge_sort — сортування злиттям однозв'язного списку;
    * merge_sorted — об'єднання двох відсортованих списків у один відсортований.
"""

from __future__ import annotations

from typing import Iterable, Iterator, Optional


class Node:
    """Вузол однозв'язного списку."""

    def __init__(self, data, next_node: Optional["Node"] = None) -> None:
        self.data = data
        self.next = next_node

    def __repr__(self) -> str:
        return f"Node({self.data!r})"


class LinkedList:
    """Однозв'язний список з базовими операціями."""

    def __init__(self, iterable: Optional[Iterable] = None) -> None:
        self.head: Optional[Node] = None
        if iterable is not None:
            for value in iterable:
                self.append(value)

    def append(self, data) -> None:
        """Додати елемент у кінець списку (O(n))."""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def prepend(self, data) -> None:
        """Додати елемент на початок списку (O(1))."""
        self.head = Node(data, self.head)

    def __iter__(self) -> Iterator:
        current = self.head
        while current is not None:
            yield current.data
            current = current.next

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def __repr__(self) -> str:
        return " -> ".join(repr(value) for value in self) or "<empty>"

    # ------------------------------------------------------------------
    # Завдання: реверс, сортування, злиття
    # ------------------------------------------------------------------

    def reverse(self) -> None:
        """Реверсувати список на місці, перевизначивши посилання між вузлами.

        Складність O(n) за часом, O(1) за пам'яттю.
        """
        previous: Optional[Node] = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        self.head = previous

    def sort(self) -> None:
        """Відсортувати список за зростанням алгоритмом сортування злиттям."""
        self.head = self._merge_sort(self.head)

    @classmethod
    def _merge_sort(cls, head: Optional[Node]) -> Optional[Node]:
        if head is None or head.next is None:
            return head

        left_head, right_head = cls._split(head)
        left_sorted = cls._merge_sort(left_head)
        right_sorted = cls._merge_sort(right_head)
        return cls._merge_nodes(left_sorted, right_sorted)

    @staticmethod
    def _split(head: Node) -> tuple[Node, Optional[Node]]:
        """Розділити список на дві приблизно рівні половини (метод швидкого/повільного покажчика)."""
        slow = head
        fast = head.next
        while fast is not None and fast.next is not None:
            slow = slow.next  # type: ignore[assignment]
            fast = fast.next.next
        second_head = slow.next
        slow.next = None
        return head, second_head

    @staticmethod
    def _merge_nodes(
        left: Optional[Node], right: Optional[Node]
    ) -> Optional[Node]:
        """Об'єднати дві відсортовані ланцюги вузлів у одну відсортовану."""
        dummy = Node(None)
        tail = dummy
        while left is not None and right is not None:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next
        tail.next = left if left is not None else right
        return dummy.next

    @classmethod
    def merge_sorted(cls, first: "LinkedList", second: "LinkedList") -> "LinkedList":
        """Об'єднати два відсортовані списки у новий відсортований список.

        Вихідні списки не модифікуються — створюються нові вузли.
        Складність O(n + m) за часом.
        """
        merged = cls()
        a = first.head
        b = second.head
        while a is not None and b is not None:
            if a.data <= b.data:
                merged.append(a.data)
                a = a.next
            else:
                merged.append(b.data)
                b = b.next
        while a is not None:
            merged.append(a.data)
            a = a.next
        while b is not None:
            merged.append(b.data)
            b = b.next
        return merged


def _demo() -> None:
    print("=== Завдання 1. Однозв'язний список ===\n")

    original = LinkedList([5, 1, 4, 2, 8, 3, 7, 6])
    print(f"Початковий список:           {original}")

    original.reverse()
    print(f"Після reverse():             {original}")

    original.sort()
    print(f"Після sort() (merge sort):   {original}")

    list_a = LinkedList([1, 4, 4, 9, 12])
    list_b = LinkedList([2, 3, 4, 10, 11, 15, 20])
    print(f"\nСписок A (відсортований):    {list_a}")
    print(f"Список B (відсортований):    {list_b}")

    merged = LinkedList.merge_sorted(list_a, list_b)
    print(f"Об'єднаний відсортований:    {merged}")

    empty = LinkedList()
    empty.reverse()
    empty.sort()
    print(f"\nПорожній список після операцій: {empty}")
    print(
        f"Злиття порожнього зі списком A: "
        f"{LinkedList.merge_sorted(empty, list_a)}"
    )


if __name__ == "__main__":
    _demo()
