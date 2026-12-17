"""ЛР3: приёмочное функциональное тестирование (выбранный метод)."""

from conftest import VALID_RAW

from src.services.password_service import PasswordService


ACCEPTANCE = """
Требования (вариант 8):
R1. Пользователь задаёт графический пароль (≥4 точки, допустимые связи).
R2. Пароль сохраняется между сессиями.
R3. При верном шаблоне — разблокировка; при неверном — отказ.
R4. Недопустимый шаблон не сохраняется.
"""


def test_r1_set_valid_pattern(service):
    assert service.set_password(VALID_RAW).ok


def test_r2_persistence(temp_storage):
    s1 = PasswordService(storage_path=temp_storage)
    s1.set_password(VALID_RAW)
    s2 = PasswordService(storage_path=temp_storage)
    assert s2.is_configured()


def test_r3_unlock(service):
    service.set_password(VALID_RAW)
    assert service.verify(VALID_RAW)[0]
    assert not service.verify([1, 2, 3, 4, 5])[0]


def test_r4_invalid_not_stored(service):
    assert not service.set_password([0, 9, 1, 2]).ok
    assert not service.is_configured()