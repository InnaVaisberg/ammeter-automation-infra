from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Measurement:
    value: float
    ts_ms: int


@dataclass(frozen=True)
class MeasurementBatch:
    source_name: str
    measurements: List[Measurement]


@dataclass(frozen=True)
class AnalysisResult:
    n: int
    mean: float
    median: float
    std: float
    min: float
    max: float
