"""ЛР6: тестирование десктоп-приложения (логический уровень без GUI-автоматизации)."""

from src.gui.pattern_canvas import PatternInputState


def test_desktop_hit_sequence_like_drag():
    """Имитация ввода мышью: последовательные точки как при drag."""
    st = PatternInputState()
    drag = [0, 1, 2, 5, 8]
    for p in drag:
        st.add_point(p)
    ok, norm, _ = st.commit()
    assert ok and norm == (0, 1, 2, 5, 8)


def test_desktop_reset_clears_input():
    st = PatternInputState()
    st.add_point(0)
    st.reset()
    ok, _, msg = st.commit()
    assert not ok