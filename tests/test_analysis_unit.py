import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.framework.domain_models import Measurement, MeasurementBatch
from src.framework.analysis import AnalysisService
from tests.assertions import (
    ValidationConfig,
    assert_has_minimum_samples,
    assert_stats_are_consistent,
    assert_median_within_expected_range,
)


def test_analysis_service_produces_consistent_stats():
    batch = MeasurementBatch(
        source_name="unit",
        measurements=[
            Measurement(value=1.0, ts_ms=1),
            Measurement(value=2.0, ts_ms=2),
            Measurement(value=3.0, ts_ms=3),
        ],
    )

    result = AnalysisService().analyze(batch)

    cfg = ValidationConfig(min_samples=1, median_min=1.0, median_max=3.0)
    assert_has_minimum_samples(result, cfg)
    assert_stats_are_consistent(result)
    assert_median_within_expected_range(result, cfg)
