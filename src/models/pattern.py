"""Модель графического пароля на сетке 3x3 (вариант 8)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

GRID_SIZE = 3
MIN_PATTERN_LENGTH = 4
MAX_PATTERN_LENGTH = GRID_SIZE * GRID_SIZE

# Промежуточная точка при «перепрыгивании» по прямой (как в Android Pattern Lock)
_JUMP_MIDDLE: dict[tuple[int, int], int] = {
    (0, 2): 1,
    (2, 0): 1,
    (0, 6): 3,
    (6, 0): 3,
    (2, 8): 5,
    (8, 2): 5,
    (6, 8): 7,
    (8, 6): 7,
    (1, 7): 4,
    (7, 1): 4,
    (3, 5): 4,
    (5, 3): 4,
}


def _row(col: int) -> int:
    return col // GRID_SIZE


def _col(col: int) -> int:
    return col % GRID_SIZE


def are_adjacent(a: int, b: int) -> bool:
    if not (0 <= a < MAX_PATTERN_LENGTH and 0 <= b < MAX_PATTERN_LENGTH):
        return False
    dr = abs(_row(a) - _row(b))
    dc = abs(_col(a) - _col(b))
    return dr <= 1 and dc <= 1 and (dr + dc > 0)


def expand_step(current: int, nxt: int, visited: set[int]) -> list[int]:
    """Возвращает последовательность точек при переходе current -> nxt."""
    if current == nxt:
        return []
    if nxt in visited:
        return []

    key = (current, nxt)
    if key in _JUMP_MIDDLE:
        middle = _JUMP_MIDDLE[key]
        if middle not in visited:
            return [middle, nxt]
        return []

    if are_adjacent(current, nxt):
        return [nxt]

    return []


@dataclass(frozen=True)
class PatternValidationResult:
    ok: bool
    normalized: tuple[int, ...]
    message: str = ""


def normalize_raw_points(points: Iterable[int]) -> PatternValidationResult:
    """Проверяет и нормализует последовательность выбранных точек."""
    seq = list(points)
    if not seq:
        return PatternValidationResult(False, (), "Пустой шаблон")

    if any(not (0 <= p < MAX_PATTERN_LENGTH) for p in seq):
        return PatternValidationResult(False, (), "Индекс точки вне сетки 0–8")

    visited: set[int] = set()
    normalized: list[int] = []

    for i, p in enumerate(seq):
        if i == 0:
            if p in visited:
                return PatternValidationResult(False, (), "Повтор точки")
            visited.add(p)
            normalized.append(p)
            continue

        prev = normalized[-1]
        added = expand_step(prev, p, visited)
        if not added:
            return PatternValidationResult(
                False, (), f"Недопустимый переход {prev} -> {p}"
            )
        for cell in added:
            if cell in visited:
                return PatternValidationResult(False, (), "Повтор точки")
            visited.add(cell)
            normalized.append(cell)

    if len(normalized) < MIN_PATTERN_LENGTH:
        return PatternValidationResult(
            False,
            tuple(normalized),
            f"Минимальная длина — {MIN_PATTERN_LENGTH} точки",
        )

    return PatternValidationResult(True, tuple(normalized), "")


def pattern_to_string(pattern: tuple[int, ...]) -> str:
    return "-".join(str(p) for p in pattern)