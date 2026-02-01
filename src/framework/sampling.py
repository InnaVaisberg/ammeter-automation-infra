from __future__ import annotations

import time

from src.framework.domain_models import Measurement, MeasurementBatch
from src.framework.adapters import MeasurementSource


class SamplingService:
    def __init__(self, source: MeasurementSource, count: int, interval_ms: int):
        self._source = source
        self._count = count
        self._interval_ms = interval_ms

    def collect(self) -> MeasurementBatch:
        measurements = []
        for _ in range(self._count):
            ts_ms = int(time.time() * 1000)
            value = self._source.measure()
            measurements.append(Measurement(value=value, ts_ms=ts_ms))
            time.sleep(self._interval_ms / 1000.0)

        return MeasurementBatch(source_name=self._source.name, measurements=measurements)
