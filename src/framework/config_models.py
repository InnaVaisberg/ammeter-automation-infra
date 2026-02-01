from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class DeviceConfig:
    name: str
    host: str
    port: int
    command: str


@dataclass(frozen=True)
class FrameworkConfig:
    io: Dict[str, Any]
    sampling: Dict[str, Any]
    validation: Dict[str, Any]
    results: Dict[str, Any]
    devices: List[DeviceConfig]
