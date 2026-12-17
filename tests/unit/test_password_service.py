"""ЛР5: unit-тесты сервиса пароля."""

from conftest import VALID_RAW

from src.services.password_service import PasswordService


def test_set_and_verify(service):
    assert service.set_password(VALID_RAW).ok
    ok, msg = service.verify(VALID_RAW)
    assert ok and "верный" in msg.lower()


def test_verify_wrong_password(service):
    service.set_password(VALID_RAW)
    ok, _ = service.verify([0, 1, 2, 3, 4])
    assert not ok


def test_verify_before_set(service):
    ok, msg = service.verify(VALID_RAW)
    assert not ok and "не задан" in msg.lower()


def test_persistence(temp_storage):
    s1 = PasswordService(storage_path=temp_storage)
    s1.set_password(VALID_RAW)
    s2 = PasswordService(storage_path=temp_storage)
    assert s2.is_configured()
    ok, _ = s2.verify(VALID_RAW)
    assert ok


def test_clear_password(service):
    service.set_password(VALID_RAW)
    service.clear()
    assert not service.is_configured()