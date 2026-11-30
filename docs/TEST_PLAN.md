# Test Plan and Results Record

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Do not fill actual results until tests have been executed in your environment.

| ID | Test | Expected result | Actual result / evidence |
|---|---|---|---|
| T01 | Encrypt/decrypt with same key | Original text recovered | Pending |
| T02 | Same input and key twice | Same ciphertext | Pending |
| T03 | Different keys | Different ciphertext for sample | Pending |
| T04 | Empty key | Validation error | Pending |
| T05 | Unicode, punctuation, digits | Round-trip preserves characters | Pending |
| T06 | Protocol round-trip | JSON packet reconstructed | Pending |
| T07 | Oversized packet | Protocol rejects packet | Pending |
| T08 | Sender/Receiver same computer | Message delivered/decrypted | Pending |
| T09 | Two computers on LAN | Message delivered/decrypted | Pending |
| T10 | Different operating systems | Endpoints interoperate | Pending |
| T11 | Wrong key | Output differs from original | Pending |
| T12 | Wireshark TCP stream | Ciphertext visible, plaintext not transmitted | Pending |
| T13 | Receiver stopped/wrong port | Sender reports failure | Pending |
| T14 | Firewall test | Behavior matches firewall rule | Pending |

## Test record
- Test ID:
- Date/time:
- Sender OS / Python version:
- Receiver OS / Python version:
- Network type:
- Harmless test input:
- Expected result:
- Actual result:
- Pass/Fail:
- Evidence filename:
- Notes:

## Verification boundary
Unit tests do not prove GUI operation on every OS, firewall configuration, or two-machine communication. These require manual integration tests.
