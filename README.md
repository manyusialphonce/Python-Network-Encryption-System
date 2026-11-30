# CREATE A PYTHON APPLICATION IT MUST HAVE GUI THAT WILL SEND INFORMATION FROM A SENDER TO RECEIVER AND SHOULD BE ENCRYPTED and DECRYPTED INTO TWO OPERATING SYSTEMS (Wireshark)

> **Assignment objective:** Build a Python GUI application with Sender and Receiver interfaces. The Sender encrypts a message and transmits it over a network; the Receiver receives the ciphertext and decrypts it using the same secret key. Demonstrate the encrypted network traffic using Wireshark on two independent computers / operating systems.

## Project: Python GUI-Based Network Encryption and Decryption System

**Implementation:** Python 3 + Tkinter + TCP sockets + keyed classical substitution cipher  
**External dependencies:** None (Python standard library only)  
**Development environment:** PyCharm  
**Network demonstration:** Two computers on the same trusted LAN, preferably running different operating systems.

## 1. Assignment compliance

| Lecturer requirement | Project implementation |
|---|---|
| Python application | Python 3 |
| GUI | Tkinter Sender and Receiver tabs |
| Sender interface | Enter plaintext, secret key, receiver IP and port; encrypt and send |
| Receiver interface | Listen for TCP connections, receive ciphertext, enter same key, decrypt |
| Encryption and decryption | Keyed monoalphabetic substitution cipher |
| Classical technique in code | Substitution cipher in `secure_messenger/cipher.py` |
| Two operating systems / computers | Sender and Receiver run independently on two machines |
| Network transmission | TCP sockets with length-prefixed JSON framing |
| Wireshark | Capture TCP traffic and inspect TCP stream for ciphertext |
| Presentation | `docs/PRESENTATION_GUIDE.md` |
| Technical report | `docs/TECHNICAL_REPORT_TEMPLATE.md` |

## 2. Security limitation

The required classical substitution cipher is educational and **not secure for real-world confidential communication**. It is vulnerable to frequency analysis and known-plaintext attacks. TCP does not provide peer authentication or message integrity in this implementation. Never use it to transmit passwords, personal data, or confidential information.

## 3. Architecture

```text
COMPUTER A (Sender)                         COMPUTER B (Receiver)
Tkinter GUI -> keyed substitution -> TCP -> TCP server -> ciphertext GUI
                                                   -> same key -> decrypt -> plaintext
```

The secret key is never included in the network packet. The packet contains the algorithm identifier and ciphertext only.

## 4. Requirements

- Python 3.10+ recommended.
- PyCharm Community or Professional.
- Wireshark installed on at least one computer.
- Two computers on the same trusted local network.
- Firewall permission for TCP port 5000 on the Receiver computer.

No `pip install` is required.

## 5. Project structure

```text
Python-Network-Encryption-System/
├── main.py
├── secure_messenger/
│   ├── __init__.py
│   ├── cipher.py
│   ├── protocol.py
│   ├── network.py
│   └── gui.py
├── tests/
│   ├── __init__.py
│   ├── test_cipher.py
│   └── test_protocol.py
├── docs/
│   ├── PRESENTATION_GUIDE.md
│   ├── TECHNICAL_REPORT_TEMPLATE.md
│   ├── WIRESHARK_LAB.md
│   ├── TEST_PLAN.md
│   └── VIVA_QUESTIONS.md
├── .gitignore
└── requirements.txt
```

## 6. Setup in PyCharm

1. Clone/download this repository and open its folder in PyCharm.
2. Configure a Python 3.10+ interpreter.
3. Confirm Python: `python --version`.
4. Run tests: `python -m unittest discover -s tests -v`.
5. Start GUI: `python main.py`.

On some Linux installations, install the OS package `python3-tk` if Tkinter is missing.

## 7. Run across two computers

### Receiver computer (Computer B)
1. Connect both computers to the same trusted Wi-Fi/LAN.
2. Find Computer B's LAN IPv4 address: `ipconfig` on Windows; `ip addr` on Linux.
3. Run `python main.py`, open **Receiver** tab.
4. Keep bind host `0.0.0.0`, port `5000), click **Start Listening**.
5. Allow Python/TCP port 5000 through the firewall only on the trusted private network.

### Sender computer (Computer A)
1. Run the same project and open **Sender** tab.
2. Enter Computer B's LAN IPv4 address and port 5000.
3. Enter a harmless test message and shared key.
4. Click **Encrypt & Send**.

### Receiver decryption
1. The Receiver displays incoming ciphertext.
2. Enter exactly the same key and click **Decrypt Message**.
3. Verify recovered plaintext matches the Sender's original.

The key is shared manually before the test; it is not transmitted over TCP.

## 8. Wireshark demonstration

Follow `docs/WIRESHARK_LAB.md`. Capture on the active interface and use display filter:

```text
tcp.port == 5000
```

Send a distinctive test sentence, then inspect **Follow > TCP Stream**. You should see the JSON packet and ciphertext, not the original plaintext as the transmitted message body. This is not TLS; the educational ciphertext is visible to Wireshark.

Save genuine screenshots of Sender, TCP packets, TCP stream, Receiver ciphertext and decrypted plaintext. Do not fabricate evidence.

## 9. Troubleshooting

| Problem | Likely cause | Action |
|---|---|---|
| Connection refused | Receiver not listening / wrong IP or port | Start Receiver; verify address |
| Connection timed out | Firewall or network issue | Check LAN and private firewall rule |
| No message received | Receiver stopped / wrong port | Restart listener and verify port |
| Incorrect decryption | Keys differ / ciphertext changed | Use exactly the same key |
| Missing tkinter | OS package missing | Install Python Tk package for the OS |
| Port in use | Another process uses port | Choose another free port on both ends |
| No Wireshark packets | Wrong interface/filter | Capture active Wi-Fi/Ethernet; apply filter after capture |

## 10. Tests and verification

Run automated tests and record actual output. Manual tests across two physical computers, different operating systems, GUI operation and Wireshark capture remain separate verification tasks. See `docs/TEST_PLAN.md`.

## 11. Deliverables checklist

- [ ] Python source code and GUI.
- [ ] Sender and Receiver run on two independent computers.
- [ ] Same-key encryption/decryption demonstrated.
- [ ] Different-key negative test completed.
- [ ] Wireshark capture saved and reviewed.
- [ ] Genuine screenshots labelled.
- [ ] Automated test output recorded.
- [ ] Technical report completed with actual environment/results.
- [ ] Presentation prepared using `docs/PRESENTATION_GUIDE.md`.
- [ ] Able to explain substitution cipher, TCP, sockets, key sharing, Wireshark and limitations.

## 12. Academic integrity

Understand every component. Describe only tests you actually ran. Do not claim cross-OS or Wireshark verification until you have completed and documented those lab activities.
