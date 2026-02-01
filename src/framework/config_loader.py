from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

import yaml

from src.framework.config_models import DeviceConfig, FrameworkConfig


class ConfigLoader:
    def load(self, path: str) -> FrameworkConfig:
        p = Path(path)
        data: Dict[str, Any] = yaml.safe_load(p.read_text(encoding="utf-8"))

        devices_raw = data.get("devices", [])
        devices: List[DeviceConfig] = []
        for d in devices_raw:
            devices.append(
                DeviceConfig(
                    name=str(d["name"]),
                    host=str(d["host"]),
                    port=int(d["port"]),
                    command=str(d["command"]),
                )
            )

        return FrameworkConfig(
            io=data.get("io", {}),
            sampling=data.get("sampling", {}),
            validation=data.get("validation", {}),
            results=data.get("results", {}),
            devices=devices,
        )
