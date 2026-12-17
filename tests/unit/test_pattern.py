"""ЛР5: модульные (unit) тесты модели шаблона."""

import pytest

from src.models.pattern import (
    MIN_PATTERN_LENGTH,
    are_adjacent,
    expand_step,
    normalize_raw_points,
)


class TestAdjacency:
    @pytest.mark.parametrize(
        "a,b,expected",
        [
            (0, 1, True),
            (0, 3, True),
            (0, 4, True),
            (0, 8, False),
            (0, 0, False),
            (-1, 0, False),
        ],
    )
    def test_are_adjacent(self, a, b, expected):
        assert are_adjacent(a, b) is expected


class TestNormalize:
    def test_valid_simple_pattern(self):
        r = normalize_raw_points([0, 1, 2, 5])
        assert r.ok
        assert r.normalized == (0, 1, 2, 5)

    def test_jump_inserts_middle(self):
        r = normalize_raw_points([0, 2, 5, 8])
        assert r.ok
        assert r.normalized == (0, 1, 2, 5, 8)

    def test_too_short(self):
        r = normalize_raw_points([0, 1, 2])
        assert not r.ok
        assert str(MIN_PATTERN_LENGTH) in r.message

    def test_invalid_jump(self):
        r = normalize_raw_points([0, 8, 1, 2])
        assert not r.ok

    def test_repeat_in_raw(self):
        r = normalize_raw_points([0, 1, 1, 2, 3])
        assert not r.ok

    def test_out_of_range(self):
        r = normalize_raw_points([0, 1, 2, 9])
        assert not r.ok


class TestExpandStep:
    def test_adjacent_step(self):
        assert expand_step(0, 1, set()) == [1]

    def test_blocked_middle(self):
        visited = {0, 1}
        assert expand_step(0, 2, visited) == []