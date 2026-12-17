"""ЛР1: тестирование «чёрного ящика» — классы эквивалентности и граничные значения."""

import pytest

from src.models.pattern import MIN_PATTERN_LENGTH, normalize_raw_points

# Таблица проектирования тестов без знания внутренней реализации (только спецификация)

BLACK_BOX_CASES = [
    pytest.param([], False, "пустой", id="E1-empty"),
    pytest.param([0, 1, 2], False, "короткий", id="E2-below-min"),
    pytest.param([0, 1, 2, 5], True, "ровно мин", id="B1-min-length"),
    pytest.param([0, 3, 6, 7, 8], True, "валидный", id="E3-valid"),
    pytest.param([0, 8], False, "недопустимый скачок", id="E4-bad-move"),
    pytest.param([0, 1, 2, 10], False, "вне сетки", id="E5-out-of-range"),
    pytest.param([0, 2, 5, 8], True, "скачок с автоточкой", id="E6-jump-valid"),
]


@pytest.mark.parametrize("points,expected_ok,notes", BLACK_BOX_CASES)
def test_black_box_spec(points, expected_ok, notes):
    """Сверка фактического результата со спецификацией (чёрный ящик)."""
    result = normalize_raw_points(points)
    assert result.ok is expected_ok, notes


def test_boundary_min_minus_one():
    pts = list(range(MIN_PATTERN_LENGTH - 1))
    assert not normalize_raw_points(pts).ok


def test_boundary_min_exact():
    # 0-1-2 по горизонтали + 5
    assert normalize_raw_points([0, 1, 2, 5]).ok