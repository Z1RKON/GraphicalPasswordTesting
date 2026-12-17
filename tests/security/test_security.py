"""ЛР4: тестирование безопасности (выбранный вид нефункционального тестирования)."""

import json

import pytest

from conftest import VALID_RAW
from src.models.pattern import normalize_raw_points


def test_security_hash_not_plain_pattern(service):
    service.set_password(VALID_RAW)
    data = json.loads(service.storage_path.read_text(encoding="utf-8"))
    assert len(data["hash"]) == 64
    raw = service.storage_path.read_text(encoding="utf-8")
    assert "0-3-6-7-8" not in raw


def test_security_empty_pattern_rejected():
    assert not normalize_raw_points([]).ok


def test_security_no_password_file_leak_on_invalid_set(service):
    assert not service.set_password([0, 8, 1, 2, 3]).ok
    assert not service.storage_path.exists()