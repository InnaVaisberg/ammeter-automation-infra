from __future__ import annotations

import argparse

from src.framework.config_loader import ConfigLoader
from src.framework.orchestrator import Orchestrator


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to framework YAML config")
    args = parser.parse_args()

    cfg = ConfigLoader().load(args.config)
    run_id = Orchestrator(cfg).run()
    print(f"Run completed: {run_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
