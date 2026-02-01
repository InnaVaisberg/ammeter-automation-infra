from __future__ import annotations

import statistics
from typing import List

from src.framework.domain_models import MeasurementBatch, AnalysisResult


class AnalysisService:
    """
    Pure statistical analysis (no IO, no configuration, no persistence).
    """

    def analyze(self, batch: MeasurementBatch) -> AnalysisResult:
        values: List[float] = [m.value for m in batch.measurements]
        n = len(values)

        if n == 0:
            return AnalysisResult(n=0, mean=0.0, median=0.0, std=0.0, min=0.0, max=0.0)

        mean = statistics.fmean(values)
        median = statistics.median(values)
        std = statistics.pstdev(values) if n > 1 else 0.0

        return AnalysisResult(
            n=n,
            mean=mean,
            median=median,
            std=std,
            min=min(values),
            max=max(values),
        )
