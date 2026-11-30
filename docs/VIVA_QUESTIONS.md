# Likely Lecturer Questions and Answer Guide

## 1. What is encryption?
Encryption transforms readable plaintext into ciphertext using an algorithm and key.

## 2. What is decryption?
Decryption reverses encryption to recover plaintext using the correct key.

## 3. What is a substitution cipher?
A classical cipher that replaces each plaintext symbol with another symbol according to a substitution mapping.

## 4. Which cipher is implemented?
A keyed monoalphabetic substitution cipher over English A–Z. The key deterministically generates a permutation; decryption uses its inverse.

## 5. Why must both endpoints use the same key?
The Receiver must reconstruct the same substitution mapping to recover original letters.

## 6. Is the key sent over the network?
No. The key is manually shared. The packet contains algorithm identifier and ciphertext only.

## 7. What is TCP?
Transmission Control Protocol is a connection-oriented transport protocol providing ordered, reliable byte-stream delivery.

## 8. Why use TCP sockets?
Sockets provide the interface for communication between processes over a network.

## 9. Why add a length prefix?
TCP is a byte stream and does not preserve application message boundaries. A four-byte length prefix frames each JSON message.

## 10. What does Wireshark do?
It captures and analyzes network packets and protocols.

## 11. What should Wireshark show?
TCP metadata and JSON containing ciphertext, not the original plaintext message body.

## 12. Is this production-grade security?
No. Monoalphabetic substitution is weak and vulnerable to cryptanalysis. There is no peer authentication, integrity protection or TLS.

## 13. Plaintext versus ciphertext?
Plaintext is the original readable message; ciphertext is its encrypted representation.

## 14. What happens with a wrong key?
The Receiver builds a different inverse mapping, so the output will not match the original.

## 15. What is an IP address?
A network-layer address identifying a host/interface for communication.

## 16. What is a port?
A transport-layer number directing traffic to the correct application/service.

## 17. Why is packet metadata visible?
Only application message content is transformed. IP/TCP headers, endpoints, ports, timing and sizes remain visible.

## 18. Main limitations?
Weak cipher, no peer authentication, no integrity, no TLS, manual key exchange and firewall/network dependencies.

## 19. How improve for real-world use?
Use modern authenticated encryption, secure key establishment, peer authentication, replay protection, secure key storage and TLS. Keep classical cipher for the lecturer's requirement.

## 20. What is the CIA triad?
Confidentiality, Integrity and Availability. This demonstration narrowly obscures message content; it does not fully provide integrity or availability.
