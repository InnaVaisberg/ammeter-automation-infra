from __future__ import annotations

import time
import uuid
from dataclasses import asdict
from typing import Any, Dict, List

from src.framework.analysis import AnalysisService
from src.framework.comm_tcp import TcpClient, RetryPolicy, wait_for_service
from src.framework.adapters import TcpAmmeterSource
from src.framework.config_models import FrameworkConfig, DeviceConfig
from src.framework.domain_models import MeasurementBatch, AnalysisResult
from src.framework.persistence import ResultStore
from src.framework.sampling import SamplingService


class Orchestrator:
    def __init__(self, cfg: FrameworkConfig):
        self._cfg = cfg

    def run(self) -> str:
        out_dir = str(self._cfg.results.get("output_dir", "results"))
        prefix = str(self._cfg.results.get("run_id_prefix", "run"))
        run_id = f"{prefix}_{uuid.uuid4().hex[:8]}"

        store = ResultStore(out_dir)
        run_dir = store.create_run_dir(run_id)

        meta = {
            "run_id": run_id,
            "created_at_utc": store.now_utc_iso(),
            "config": {
                "io": self._cfg.io,
                "sampling": self._cfg.sampling,
                "validation": self._cfg.validation,
                "results": self._cfg.results,
                "devices": [asdict(d) for d in self._cfg.devices],
            },
        }
        store.write_json(run_dir, "metadata.json", meta)

        summary: List[Dict[str, Any]] = []

        for device in self._cfg.devices:
            try:
                summary.append(self._run_one_device(device, store, run_dir))
            except Exception as e:
                summary.append({
                    "device": device.name,
                    "status": "error",
                    "error_type": type(e).__name__,
                    "error_message": str(e),
                })

        store.write_json(run_dir, "summary.json", {"run_id": run_id, "devices": summary})
        return run_id

    def _run_one_device(self, device: DeviceConfig, store: ResultStore, run_dir: str) -> Dict[str, Any]:
        io = self._cfg.io
        sampling_cfg = self._cfg.sampling

        connect_timeout = float(io.get("connect_timeout_s", 2.0))
        read_timeout = float(io.get("read_timeout_s", 2.0))
        attempts = int(io.get("retry", {}).get("attempts", 3))
        backoff_ms = int(io.get("retry", {}).get("backoff_ms", 200))

        count = int(sampling_cfg.get("count", 10))
        interval_ms = int(sampling_cfg.get("interval_ms", 100))

        t0 = time.perf_counter()
        wait_for_service(device.host, device.port, timeout_s=10.0)
        t1 = time.perf_counter()

        client = TcpClient(device.host, device.port, connect_timeout, read_timeout)
        retry = RetryPolicy(attempts, backoff_ms)
        source = TcpAmmeterSource(device.name, client, device.command, retry)

        sampler = SamplingService(source, count=count, interval_ms=interval_ms)

        t2 = time.perf_counter()
        batch: MeasurementBatch = sampler.collect()
        t3 = time.perf_counter()

        analyzer = AnalysisService()
        result: AnalysisResult = analyzer.analyze(batch)
        t4 = time.perf_counter()

        timings_ms = {
            "wait_ms": int((t1 - t0) * 1000),
            "sampling_ms": int((t3 - t2) * 1000),
            "analysis_ms": int((t4 - t3) * 1000),
        }

        store.persist_device_result(run_dir, device.name, batch, result, timings_ms)

        return {
            "device": device.name,
            "status": "ok",
            "n": result.n,
            "timings_ms": timings_ms,
        }



