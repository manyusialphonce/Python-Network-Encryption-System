# Wireshark Practical Lab — Evidence Procedure

## Purpose
Verify what the application actually transmits over TCP. The application encrypts the message before sending it. Wireshark captures and analyzes the network packets; it does not perform the encryption.

## Lab setup
- Computer A: Sender application.
- Computer B: Receiver application and Wireshark (or capture on either computer).
- Both computers connected to the same trusted LAN.
- Receiver listening on TCP port 5000.
- Use non-sensitive sample text only.

## Capture steps
1. Open Wireshark and select the active Wi-Fi or Ethernet interface. Start capture.
2. Start Receiver on Computer B, listening on port 5000.
3. On Computer A, send a distinctive sample message, e.g. `NETWORK SECURITY CLASS DEMO 2026`.
4. Apply display filter: `tcp.port == 5000`.
5. Select a packet belonging to the connection.
6. Right-click and choose **Follow > TCP Stream**.
7. Inspect the application data. JSON should contain the algorithm identifier and ciphertext field; the original plaintext sentence should not appear as the transmitted message.
8. Inspect source/destination IPs, ports, flags, sequence and acknowledgement numbers if asked.

## Expected observation
- TCP connection and packet metadata remain visible.
- Ciphertext is visible because this is a classroom cipher and not TLS.
- Secret key is not part of the transmitted JSON packet.
- Original plaintext should appear only in Sender GUI and after successful decryption in Receiver GUI.

## Evidence to save
Save genuine screenshots from your own test:
1. `evidence/01-sender-encrypted.png`
2. `evidence/02-wireshark-packets.png`
3. `evidence/03-wireshark-stream.png`
4. `evidence/04-receiver-ciphertext.png`
5. `evidence/05-receiver-decrypted.png`

Create an `evidence/` folder and add only real screenshots. Do not manipulate technical evidence.

## Important interpretation
This shows the application applies an educational substitution cipher before transmission. It does not prove strong security. Monoalphabetic substitution is vulnerable to classical cryptanalysis. IP addresses, ports, timing and packet sizes remain visible.
