"""Length-prefixed JSON protocol used over TCP."""
from __future__ import annotations

import json
import socket
import struct
from typing import Any

MAX_PACKET_SIZE = 1_048_576  # 1 MiB


class ProtocolError(ValueError):
    """Raised for malformed or oversized application packets."""


def encode_packet(payload: dict[str, Any]) -> bytes:
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    if not body or len(body) > MAX_PACKET_SIZE:
        raise ProtocolError("Packet is empty or exceeds the 1 MiB limit.")
    return struct.pack("!I", len(body)) + body


def _recv_exact(sock: socket.socket, size: int) -> bytes:
    chunks = bytearray()
    while len(chunks) < size:
        chunk = sock.recv(size - len(chunks))
        if not chunk:
            raise ConnectionError("Connection closed before the complete packet arrived.")
        chunks.extend(chunk)
    return bytes(chunks)


def receive_packet(sock: socket.socket) -> dict[str, Any]:
    header = _recv_exact(sock, 4)
    (length,) = struct.unpack("!I", header)
    if length < 1 or length > MAX_PACKET_SIZE:
        raise ProtocolError("Invalid packet length.")
    body = _recv_exact(sock, length)
    try:
        payload = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ProtocolError("Packet is not valid UTF-8 JSON.") from exc
    if not isinstance(payload, dict):
        raise ProtocolError("Packet root must be a JSON object.")
    return payload
