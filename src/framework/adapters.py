from __future__ import annotations

from abc import ABC, abstractmethod

from src.framework.comm_tcp import TcpClient, RetryPolicy


class MeasurementSource(ABC):
    @property
    @abstractmethod
    def name(self) -> str: ...

    @abstractmethod
    def measure(self) -> float: ...


class TcpAmmeterSource(MeasurementSource):
    def __init__(self, name: str, client: TcpClient, command: str, retry: RetryPolicy):
        self._name = name
        self._client = client
        self._command = command
        self._retry = retry

    @property
    def name(self) -> str:
        return self._name

    def measure(self) -> float:
        def _one() -> str:
            with self._client.connect() as sock:
                return self._client.request(sock, self._command)

        raw = self._retry.run(_one)

        if raw == "":
            raise ValueError(
                f"Empty response from device '{self._name}' for command {self._command!r}"
            )

        # If emulator response is not a pure float, adjust parsing here (single place).
        return float(raw)
