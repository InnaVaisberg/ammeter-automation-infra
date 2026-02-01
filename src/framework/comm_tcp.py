from __future__ import annotations

import socket
import time
from contextlib import contextmanager
from typing import Callable, Optional


class RetryPolicy:
    def __init__(self, attempts: int, backoff_ms: int):
        self.attempts = attempts
        self.backoff_ms = backoff_ms

    def run(self, fn: Callable[[], str]) -> str:
        last_exc: Optional[BaseException] = None
        for _ in range(self.attempts):
            try:
                return fn()
            except (OSError, TimeoutError, ValueError) as e:
                last_exc = e
                time.sleep(self.backoff_ms / 1000.0)
        raise last_exc  # type: ignore[misc]


class TcpClient:
    def __init__(self, host: str, port: int, connect_timeout_s: float, read_timeout_s: float):
        self.host = host
        self.port = port
        self.connect_timeout_s = connect_timeout_s
        self.read_timeout_s = read_timeout_s

    @contextmanager
    def connect(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.connect_timeout_s)
        sock.connect((self.host, self.port))
        sock.settimeout(self.read_timeout_s)
        try:
            yield sock
        finally:
            sock.close()

    def request(self, sock: socket.socket, payload: str) -> str:
        sock.sendall(payload.encode("utf-8"))
        data = sock.recv(4096)
        return data.decode("utf-8").strip()


def wait_for_service(host: str, port: int, timeout_s: float) -> None:
    end = time.time() + timeout_s
    last_exc: Optional[BaseException] = None

    while time.time() < end:
        try:
            sock = socket.create_connection((host, port), timeout=1.0)
            sock.close()
            return
        except Exception as e:
            last_exc = e
            time.sleep(0.2)

    raise TimeoutError(f"Service not available: {host}:{port}") from last_exc
