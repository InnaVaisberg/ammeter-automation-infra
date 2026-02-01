from __future__ import annotations

import argparse
import socket
import time


CANDIDATE_COMMANDS = [
    "MEASURE",
    "MEASURE\n",
    "MEASURE\r\n",
    "MEASURE_GREENLEE -get_measurement",
    "MEASURE_ENTES -get_measurement",
    "MEASURE_CIRCUTOR -get_measurement",
    "MEASURE_GREENLEE -get_measurement\n",
    "MEASURE_ENTES -get_measurement\n",
    "MEASURE_CIRCUTOR -get_measurement\n",
    "MEASURE_GREENLEE -get_measurement\r\n",
    "MEASURE_ENTES -get_measurement\r\n",
    "MEASURE_CIRCUTOR -get_measurement\r\n",
]


def probe(host: str, port: int, cmd: str) -> None:
    print("=" * 60)
    print(f"PORT: {port} | CMD repr: {cmd!r}")

    with socket.create_connection((host, port), timeout=3) as s:
        s.settimeout(3)
        s.sendall(cmd.encode("utf-8"))

        chunks = []
        deadline = time.time() + 1.0
        while time.time() < deadline:
            try:
                data = s.recv(4096)
                if not data:
                    break
                chunks.append(data)
                time.sleep(0.05)
            except socket.timeout:
                break

    raw = b"".join(chunks)
    print(f"Received bytes: {len(raw)}")
    print(f"Raw bytes repr: {raw!r}")
    text = raw.decode("utf-8", errors="replace").strip()
    print(f"Decoded/stripped: {text!r}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, required=True)
    args = parser.parse_args()

    for cmd in CANDIDATE_COMMANDS:
        try:
            probe(args.host, args.port, cmd)
        except Exception as e:
            print("=" * 60)
            print(f"PORT: {args.port} | CMD repr: {cmd!r}")
            print(f"ERROR: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
