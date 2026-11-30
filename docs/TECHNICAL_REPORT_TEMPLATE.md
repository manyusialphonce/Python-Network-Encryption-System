# Technical Report: Python GUI-Based Network Encryption and Decryption System

> Complete this report using your actual implementation, operating systems, screenshots and test results. Remove instructional placeholders before submission.

## 1. Introduction
Describe the need to demonstrate encryption/decryption and observe network traffic in a controlled environment.

## 2. Problem statement
Plaintext messages can be read by observers who inspect network traffic. This project transforms the message into ciphertext before transmission.

## 3. Objectives
- Develop a Python GUI with Sender and Receiver interfaces.
- Implement a classical keyed substitution cipher.
- Transmit ciphertext over TCP/IP between two computers.
- Decrypt received ciphertext using the same shared key.
- Inspect network traffic using Wireshark.

## 4. Scope and assumptions
Document computers, operating systems, LAN arrangement, port, Python version and Wireshark version actually used.

## 5. Tools and technologies
Python, Tkinter, TCP sockets, JSON framing, PyCharm, Wireshark and Git/GitHub.

## 6. System design
Insert the architecture diagram from README. Explain Sender, cipher, TCP client, TCP server, Receiver and decryption flow.

## 7. Cryptographic method
1. Both parties share a key.
2. A deterministic key-derived permutation of A–Z is generated.
3. Sender maps plaintext letters to substituted letters.
4. Receiver reconstructs the inverse mapping using the same key.
5. Non-alphabetic characters are preserved.

Discuss why classical substitution is weak and unsuitable for production.

## 8. Network protocol
Explain TCP connection, source/destination IP and ports, length-prefixed message framing, JSON payload and why the secret key is not sent.

## 9. Implementation
Explain `cipher.py`, `protocol.py`, `network.py`, `gui.py` and `main.py`.

## 10. Testing and results
Insert actual automated test output and actual two-machine integration test results. Include failures and fixes honestly.

## 11. Wireshark analysis
Insert genuine screenshots. Explain display filter, TCP stream, ciphertext observation and visible metadata.

## 12. Security analysis and limitations
- Classical substitution is vulnerable to frequency analysis.
- No cryptographic integrity/authentication.
- No peer identity verification.
- TCP metadata remains visible.
- No TLS.
- Educational demonstration only.

## 13. Conclusion
Summarize what was implemented and what was actually verified.

## 14. References
- Python documentation: https://docs.python.org/3/
- Python socket documentation: https://docs.python.org/3/library/socket.html
- Tkinter documentation: https://docs.python.org/3/library/tkinter.html
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- NIST Cryptographic Standards and Guidelines: https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines
