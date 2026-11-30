import socket
import unittest
from secure_messenger.protocol import encode_packet, receive_packet, ProtocolError


class ProtocolTests(unittest.TestCase):
    def test_packet_round_trip(self):
        expected = {"type": "encrypted_message", "ciphertext": "XyZ-123"}
        left, right = socket.socketpair()
        try:
            left.sendall(encode_packet(expected))
            self.assertEqual(receive_packet(right), expected)
        finally:
            left.close()
            right.close()

    def test_oversized_packet_rejected(self):
        with self.assertRaises(ProtocolError):
            encode_packet({"message": "x" * (1_048_577)})


if __name__ == "__main__":
    unittest.main()
