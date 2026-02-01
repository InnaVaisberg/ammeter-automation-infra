from __future__ import annotations

import json
import os
from dataclasses import asdict
from datetime import datetime, timezone
from typing import Any, Dict

from src.framework.domain_models import MeasurementBatch, AnalysisResult


class ResultStore:
    def __init__(self, output_dir: str):
        self._output_dir = output_dir

    def create_run_dir(self, run_id: str) -> str:
        run_dir = os.path.join(self._output_dir, run_id)
        os.makedirs(run_dir, exist_ok=True)
        return run_dir

    def write_json(self, run_dir: str, filename: str, payload: Dict[str, Any]) -> str:
        path = os.path.join(run_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        return path

    def persist_device_result(
        self,
        run_dir: str,
        device_name: str,
        batch: MeasurementBatch,
        result: AnalysisResult,
        timings_ms: Dict[str, int],
    ) -> str:
        payload = {
            "device": device_name,
            "timings_ms": timings_ms,
            "analysis": asdict(result),
            "measurements": [asdict(m) for m in batch.measurements],
        }
        return self.write_json(run_dir, f"{device_name}.json", payload)

    @staticmethod
    def now_utc_iso() -> str:
        return datetime.now(timezone.utc).isoformat()
