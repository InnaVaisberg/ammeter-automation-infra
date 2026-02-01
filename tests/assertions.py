from __future__ import annotations

from dataclasses import dataclass

from src.framework.domain_models import AnalysisResult


@dataclass(frozen=True)
class ValidationConfig:
    min_samples: int
    median_min: float
    median_max: float


def assert_has_minimum_samples(result: AnalysisResult, cfg: ValidationConfig) -> None:
    assert result.n >= cfg.min_samples, f"Expected at least {cfg.min_samples} samples, got {result.n}"


def assert_stats_are_consistent(result: AnalysisResult) -> None:
    assert result.min <= result.median <= result.max, (
        f"Inconsistent stats: min={result.min}, median={result.median}, max={result.max}"
    )


def assert_median_within_expected_range(result: AnalysisResult, cfg: ValidationConfig) -> None:
    assert cfg.median_min <= result.median <= cfg.median_max, (
        f"Median out of range: median={result.median}, expected [{cfg.median_min}, {cfg.median_max}]"
    )
