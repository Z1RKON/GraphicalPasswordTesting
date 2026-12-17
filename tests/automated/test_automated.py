"""ЛР2: автоматизированное тестирование (выбранный метод)."""

from conftest import VALID_RAW
from src.gui.pattern_canvas import PatternInputState
from src.services.password_service import PasswordService


def test_smoke_imports():
    import src.gui.app  # noqa: F401
    import src.models.pattern  # noqa: F401


def test_smoke_set_and_verify(service):
    assert service.set_password(VALID_RAW).ok
    ok, _ = service.verify(VALID_RAW)
    assert ok


def test_automated_pattern_input_commit():
    st = PatternInputState()
    for p in VALID_RAW:
        st.add_point(p)
    ok, norm, msg = st.commit()
    assert ok and len(norm) >= 4 and msg == ""


def test_automated_validate_api():
    r = PasswordService().validate_pattern([0, 2, 5, 8])
    assert r.ok