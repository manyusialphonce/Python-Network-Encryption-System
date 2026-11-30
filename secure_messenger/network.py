"""TCP client and receiver server."""
from __future__ import annotations

import socket
import threading
from typing import Callable, Any

from .protocol import encode_packet, receive_packet

DEFAULT_PORT = 5000
CONNECT_TIMEOUT = 8


def send_ciphertext(host: str, port: int, ciphertext: str) -> None:
    """Send ciphertext to a listening receiver; the secret key is never sent."""
    packet = {
        "type": "encrypted_message",
        "algorithm": "KEYED-MONOALPHABETIC-SUBSTITUTION",
        "ciphertext": ciphertext,
    }
    with socket.create_connection((host, port), timeout=CONNECT_TIMEOUT) as client:
        client.sendall(encode_packet(packet))


class ReceiverServer:
    """Small threaded TCP server suitable for a controlled classroom LAN."""

    def __init__(
        self,
        host: str,
        port: int,
        on_message: Callable[[dict[str, Any]], None],
        on_error: Callable[[str], None] | None = None,
    ) -> None:
        self.host = host
        self.port = port
        self.on_message = on_message
        self.on_error = on_error or (lambda _message: None)
        self._server: socket.socket | None = None
        self._thread: threading.Thread | None = None
        self._stop = threading.Event()

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            raise RuntimeError("Receiver is already running.")
        self._stop.clear()
        self._server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            self._server.bind((self.host, self.port))
            self._server.listen(5)
            self._server.settimeout(0.5)
        except OSError:
            self._server.close()
            self._server = None
            raise
        self._thread = threading.Thread(target=self._accept_loop, daemon=True)
        self._thread.start()

    def _accept_loop(self) -> None:
        assert self._server is not None
        while not self._stop.is_set():
            try:
                connection, _address = self._server.accept()
            except socket.timeout:
                continue
            except OSError:
                if not self._stop.is_set():
                    self.on_error("Receiver socket stopped unexpectedly.")
                break
            with connection:
                connection.settimeout(10)
                try:
                    payload = receive_packet(connection)
                    if payload.get("type") != "encrypted_message":
                        raise ValueError("Unsupported message type.")
                    if payload.get("algorithm") != "KEYED-MONOALPHABETIC-SUBSTITUTION":
                        raise ValueError("Unsupported encryption algorithm.")
                    if not isinstance(payload.get("ciphertext"), str):
                        raise ValueError("Ciphertext field is missing or invalid.")
                    self.on_message(payload)
                except (OSError, ValueError, ConnectionError) as exc:
                    self.on_error(str(exc))

    def stop(self) -> None:
        self._stop.set()
        if self._server is not None:
            try:
                self._server.close()
            except OSError:
                pass
            self._server = None
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        self._thread = None
