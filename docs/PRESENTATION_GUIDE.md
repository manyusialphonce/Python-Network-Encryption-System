# Presentation Guide — Suggested 8–10 Slides

## Slide 1 — Title
Python GUI-Based Network Encryption and Decryption System. Include your name, course, lecturer and date.

## Slide 2 — Problem and motivation
Explain why plaintext sent across a network can be read by anyone able to inspect traffic.

## Slide 3 — Objectives and requirements
Show Python GUI, Sender/Receiver, classical substitution cipher, TCP communication, two computers/OSs and Wireshark requirements.

## Slide 4 — System architecture
Plaintext → keyed substitution encryption → ciphertext → TCP/IP → Receiver → same key → decryption → plaintext.

## Slide 5 — Cryptographic technique
Explain substitution mapping, key-derived alphabet permutation and inverse mapping. State that it is a classical educational cipher.

## Slide 6 — GUI and implementation
Demonstrate Sender and Receiver tabs. Explain `cipher.py`, `protocol.py`, `network.py` and `gui.py`.

## Slide 7 — Live demonstration
1. Start Receiver on Computer B.
2. Show listening state.
3. Send a sample message from Computer A.
4. Show ciphertext on Sender and Receiver.
5. Enter same key on Receiver and decrypt.
6. Compare recovered plaintext with original.

## Slide 8 — Wireshark analysis
Show filter `tcp.port == 5000`, captured packets and Follow TCP Stream. Explain ciphertext and visible metadata.

## Slide 9 — Testing, findings and limitations
Show actual test output and real cross-computer results. Explain weak cipher, no authentication/integrity and visible metadata.

## Slide 10 — Conclusion and questions
Summarize learning outcomes and invite questions.

## Demonstration preparation
- Test both computers and firewall rules before presentation.
- Keep harmless sample text ready.
- Know Receiver IP address.
- Ensure both sides use exactly the same key.
- Start Wireshark capture before sending.
- Keep genuine screenshots as fallback.
- Never claim a test passed if it was not run.
