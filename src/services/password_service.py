"""Сервис установки и проверки графического пароля."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from src.models.pattern import PatternValidationResult, normalize_raw_points, pattern_to_string


def _hash_pattern(normalized: tuple[int, ...], salt: str) -> str:
    payload = f"{pattern_to_string(normalized)}:{salt}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass
class PasswordService:
    """Хранит хеш пароля; соль генерируется при первой установке."""

    storage_path: Path | None = None
    _salt: str = field(default="skfu-lab8-default-salt", repr=False)
    _password_hash: str | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        if self.storage_path and self.storage_path.is_file():
            self._load()

    def validate_pattern(self, points: Iterable[int]) -> PatternValidationResult:
        return normalize_raw_points(points)

    def is_configured(self) -> bool:
        return self._password_hash is not None

    def set_password(self, points: Iterable[int]) -> PatternValidationResult:
        result = self.validate_pattern(points)
        if not result.ok:
            return result
        self._password_hash = _hash_pattern(result.normalized, self._salt)
        self._persist()
        return result

    def verify(self, points: Iterable[int]) -> tuple[bool, str]:
        if not self.is_configured():
            return False, "Пароль ещё не задан"
        result = self.validate_pattern(points)
        if not result.ok:
            return False, result.message
        expected = _hash_pattern(result.normalized, self._salt)
        if expected == self._password_hash:
            return True, "Пароль верный"
        return False, "Неверный графический пароль"

    def clear(self) -> None:
        self._password_hash = None
        if self.storage_path and self.storage_path.is_file():
            self.storage_path.unlink(missing_ok=True)

    def _persist(self) -> None:
        if not self.storage_path:
            return
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        data = {"salt": self._salt, "hash": self._password_hash}
        self.storage_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def _load(self) -> None:
        data = json.loads(self.storage_path.read_text(encoding="utf-8"))
        self._salt = data.get("salt", self._salt)
        self._password_hash = data.get("hash")