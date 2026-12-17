"""Логика ввода шаблона мышью (без привязки к Tk)."""

from __future__ import annotations

from dataclasses import dataclass, field

from src.models.pattern import normalize_raw_points


@dataclass
class PatternInputState:
    """Накапливает точки при «рисовании» пароля."""

    raw_points: list[int] = field(default_factory=list)

    def reset(self) -> None:
        self.raw_points.clear()

    def add_point(self, index: int) -> None:
        if index < 0 or index > 8:
            return
        if self.raw_points and self.raw_points[-1] == index:
            return
        self.raw_points.append(index)

    def commit(self) -> tuple[bool, tuple[int, ...], str]:
        result = normalize_raw_points(self.raw_points)
        return result.ok, result.normalized, result.message