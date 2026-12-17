"""Общие фикстуры для лабораторных тестов."""

from __future__ import annotations

import tempfile
from pathlib import Path

import pytest

from src.services.password_service import PasswordService

# Эталонный валидный шаблон: зигзаг по левому столбцу и низу
VALID_PATTERN = (0, 3, 6, 7, 8)
VALID_RAW = [0, 3, 6, 7, 8]
# С «перепрыгиванием» 0 -> 2 (автовставка 1)
VALID_JUMP_RAW = [0, 2, 5, 8]


@pytest.fixture
def temp_storage() -> Path:
    with tempfile.TemporaryDirectory() as d:
        yield Path(d) / "pwd.json"


@pytest.fixture
def service(temp_storage: Path) -> PasswordService:
    return PasswordService(storage_path=temp_storage)