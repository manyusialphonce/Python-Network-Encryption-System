# CREATE A PYTHON APPLICATION IT MUST HAVE GUI THAT WILL SEND INFORMATION FROM A SENDER TO RECEIVER AND SHOULD BE ENCRYPTED and DECRYPTED INTO TWO OPERATING SYSTEMS (Wireshark)

> **Assignment objective:** Build a Python GUI application with Sender and Receiver interfaces. The Sender encrypts a message and transmits it over a network; the Receiver receives the ciphertext and decrypts it using the same secret key. Demonstrate the encrypted network traffic using Wireshark on two independent computers running two operating systems.

# Python GUI-Based Network Encryption and Decryption System

A classroom demonstration of classical substitution encryption, TCP socket communication, GUI-based messaging, and packet inspection with Wireshark.

| Item | Details |
|---|---|
| Language | Python 3.10+ recommended |
| GUI | Tkinter (Python standard library) |
| Network | TCP sockets |
| Classical cipher | Keyed monoalphabetic substitution |
| Message format | Length-prefixed JSON |
| IDE | PyCharm Community or Professional |
| Packet analysis | Wireshark |
| Default TCP port | 5000 |
| Third-party Python packages | None required |

> **Important:** This project implements a classical substitution cipher because the assignment requires a classical cryptographic technique. It is for learning and demonstration only. It is not suitable for protecting real confidential information.

---

## Table of contents

1. [Assignment requirements and completion criteria](#1-assignment-requirements-and-completion-criteria)
2. [What the application does](#2-what-the-application-does)
3. [How the system works](#3-how-the-system-works)
4. [Project architecture and files](#4-project-architecture-and-files)
5. [Requirements before starting](#5-requirements-before-starting)
6. [Get the project from GitHub](#6-get-the-project-from-github)
7. [Open and configure the project in PyCharm](#7-open-and-configure-the-project-in-pycharm)
8. [Run and test the application on one computer](#8-run-and-test-the-application-on-one-computer)
9. [Run the application between two computers and two operating systems](#9-run-the-application-between-two-computers-and-two-operating-systems)
10. [Capture and analyze traffic using Wireshark](#10-capture-and-analyze-traffic-using-wireshark)
11. [Run automated tests](#11-run-automated-tests)
12. [Record evidence and complete the technical report](#12-record-evidence-and-complete-the-technical-report)
13. [Prepare and deliver the presentation](#13-prepare-and-deliver-the-presentation)
14. [Troubleshooting](#14-troubleshooting)
15. [Security analysis and limitations](#15-security-analysis-and-limitations)
16. [Final submission checklist](#16-final-submission-checklist)
17. [Learning references](#17-learning-references)

---

## 1. Assignment requirements and completion criteria

The lecturer's assignment is reproduced at the top of this README. The implementation addresses the requirements as follows:

| Requirement | Where/how it is addressed |
|---|---|
| Python application | `main.py` and `secure_messenger/` |
| GUI | Tkinter interface in `secure_messenger/gui.py` |
| Sender | Enters destination IP, port, shared key and plaintext |
| Receiver | Listens for incoming TCP connection and displays ciphertext |
| Encryption/decryption | Keyed classical substitution cipher in `cipher.py` |
| Classical cryptographic technique | Monoalphabetic substitution |
| Network communication | TCP client/server in `network.py` |
| Message framing | Length-prefixed JSON in `protocol.py` |
| Two computers / two operating systems | Complete the practical lab in section 9 |
| Wireshark | Capture and inspect the TCP traffic in section 10 |
| Presentation | `docs/PRESENTATION_GUIDE.md` |
| Technical report | `docs/TECHNICAL_REPORT_TEMPLATE.md` |
| Test plan and viva preparation | `docs/TEST_PLAN.md` and `docs/VIVA_QUESTIONS.md` |

**Important completion distinction:** Source code and instructions do not prove that a two-computer, cross-operating-system demonstration or Wireshark capture has been performed. Mark those items complete only after you run the practical tests and save genuine evidence.

---

## 2. What the application does

The application has two tabs:

### Sender
- Enter the Receiver computer's IP address and TCP port.
- Enter a shared secret key.
- Type the original (plaintext) message.
- Select **Encrypt & Send**.
- The application encrypts the message locally, displays a ciphertext preview, then sends the ciphertext to the Receiver.

### Receiver
- Bind the receiver to `0.0.0.0` and the agreed TCP port.
- Select **Start Listening**.
- Receive and display the ciphertext sent by the Sender.
- Enter the same shared secret key.
- Select **Decrypt Message**.
- View the recovered plaintext.

The shared key must be agreed between the two users beforehand. **The key is not included in the TCP message.**

---

## 3. How the system works

The communication flow is:

```text
COMPUTER A — SENDER                         COMPUTER B — RECEIVER
-------------------                         ---------------------
User enters plaintext                       Receiver starts TCP listener
        |
User enters shared key                      Waits for incoming connection
        |
Substitution cipher encrypts
        |
Ciphertext preview
        |
TCP client sends JSON packet  ------------> TCP server receives packet
                                                  |
                                           Displays ciphertext
                                                  |
                                           User enters same key
                                                  |
                                           Substitution decrypts
                                                  |
                                           Displays plaintext
```

### Cryptographic process

1. Sender and Receiver agree on the same non-empty key.
2. The application derives a repeatable substitution alphabet from that key.
3. Sender substitutes letters A–Z to create ciphertext.
4. Sender transmits ciphertext and an algorithm identifier over TCP.
5. Receiver uses the same key to recreate the inverse substitution mapping.
6. Receiver decrypts the ciphertext and displays the original message.

The implementation preserves case, spaces, punctuation, digits and non-ASCII characters. The cipher only transforms English alphabet letters A–Z.

### Network packet

The application sends a JSON object containing:
- Message type.
- Algorithm identifier.
- Ciphertext.

It does not include the shared secret key or original plaintext field. TCP is a byte stream, so the application adds a four-byte length header to identify the complete JSON message.

---

## 4. Project architecture and files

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
├── requirements.txt
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Starts the desktop application |
| `cipher.py` | Implements encryption and decryption |
| `protocol.py` | Encodes/receives framed JSON packets |
| `network.py` | Implements TCP Sender and Receiver |
| `gui.py` | Builds the Sender and Receiver GUI |
| `test_cipher.py` | Tests cipher behaviour |
| `test_protocol.py` | Tests packet framing and validation |
| `WIRESHARK_LAB.md` | Detailed packet-capture procedure |
| `TEST_PLAN.md` | Manual and automated test record |
| `PRESENTATION_GUIDE.md` | Suggested presentation structure |
| `VIVA_QUESTIONS.md` | Questions to prepare for |
| `TECHNICAL_REPORT_TEMPLATE.md` | Report structure |

---

## 5. Requirements before starting

Prepare the following:

- Two computers for the final demonstration.
- Two operating systems if available (for example, Windows and Ubuntu Linux).
- Python 3.10 or later installed on both computers.
- PyCharm installed on the development computer(s).
- Wireshark installed on at least one computer.
- Both computers connected to the same trusted local network (LAN/Wi-Fi).
- Permission to run the application and allow the selected TCP port through the local firewall.

### Check Python

Open PowerShell / Command Prompt on Windows, or Terminal on Linux:

```bash
python --version
```

If that command is unavailable on Windows, try:

```powershell
py --version
```

On some Linux distributions, use:

```bash
python3 --version
```

### Check Tkinter

Run:

```bash
python -m tkinter
```

A small Tkinter test window should open. On Linux, if Tkinter is missing, install the operating-system package:

```bash
sudo apt update
sudo apt install python3-tk
```

No third-party Python package installation is required for the current implementation. The `requirements.txt` file is retained for project dependency documentation.

---

## 6. Get the project from GitHub

Repository:

**https://github.com/manyusialphonce/Python-Network-Encryption-System**

### Option A — Clone using Git

Open a terminal in the directory where you keep projects:

```bash
git clone https://github.com/manyusialphonce/Python-Network-Encryption-System.git
cd Python-Network-Encryption-System
```

### Option B — Download ZIP

1. Open the repository link above.
2. Select **Code**.
3. Select **Download ZIP**.
4. Extract the ZIP file.
5. Locate the extracted `Python-Network-Encryption-System` folder.

Do not open only an individual Python file. Open the complete project root folder so Python can resolve the `secure_messenger` package correctly.

---

## 7. Open and configure the project in PyCharm

1. Start PyCharm.
2. Select **Open**.
3. Browse to the extracted/cloned `Python-Network-Encryption-System` folder.
4. Open the project root (the folder containing `main.py`).
5. Allow PyCharm to index the project.
6. Open **Settings → Project → Python Interpreter** (wording may differ by PyCharm version).
7. Select an existing Python 3.10+ interpreter or create a project virtual environment.
8. Open the PyCharm terminal and verify:

```bash
python --version
```

9. Run the application using the terminal:

```bash
python main.py
```

Alternatively, right-click `main.py` and select **Run 'main'**.

### If you want to create a virtual environment manually

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
```

If PowerShell blocks virtual-environment activation, you can select the `.venv` interpreter in PyCharm or use Command Prompt activation:

```bat
.venv\Scripts\activate.bat
```

No `pip install` command is needed for the current project because it uses Python standard-library modules.

---

## 8. Run and test the application on one computer

Do this first before moving to two computers. It helps isolate application issues from LAN/firewall issues.

1. Open the project in PyCharm.
2. Run `python main.py`.
3. The application window should show **Sender** and **Receiver** tabs.
4. Open the **Receiver** tab.
5. Keep Bind address as `0.0.0.0`, port as `5000`, and click **Start Listening**.
6. Open the **Sender** tab.
7. Set Receiver IP address to `127.0.0.1` (loopback address for the same computer).
8. Set port to `5000`.
9. Enter a test key, for example `ClassDemo2026`.
10. Enter harmless sample text, for example `NETWORK SECURITY CLASS DEMO`.
11. Click **Encrypt & Send**.
12. Return to the Receiver tab and confirm ciphertext appears.
13. Enter exactly `ClassDemo2026` in the Receiver key field.
14. Click **Decrypt Message**.
15. Confirm the recovered plaintext exactly matches the original Sender message.
16. Stop the listener when finished.

This is a local smoke test only. It does not satisfy the two-computer/two-operating-system requirement.

---

## 9. Run the application between two computers and two operating systems

This is a central practical requirement of the assignment.

### 9.1 Prepare both computers

- Connect Computer A (Sender) and Computer B (Receiver) to the same trusted LAN/Wi-Fi.
- Ensure both computers can communicate with each other.
- Run the same project version on both computers.
- Confirm Python and Tkinter work on both.
- Choose the same TCP port on both ends. The default is `5000`.

Do not expose the Receiver port to the public internet. Use a trusted private network and temporary, narrowly scoped firewall access.

### 9.2 Find the Receiver computer's LAN IP address

**On Windows (Computer B):**

Open PowerShell or Command Prompt:

```powershell
ipconfig
```

Find the active Wi-Fi or Ethernet adapter and note its **IPv4 Address**, for example `192.168.1.20`. Use the actual address displayed on your computer, not this example.

**On Linux (Computer B):**

```bash
ip addr
```

Find the IPv4 address on the active Wi-Fi/Ethernet interface (often named `wlan0`, `wlp...`, `eth0` or `enp...`). Do not use `127.0.0.1` for a remote computer.

### 9.3 Start the Receiver on Computer B

1. Open the project in PyCharm.
2. Run `python main.py`.
3. Select the **Receiver** tab.
4. Set Bind address to `0.0.0.0`.
5. Set TCP port to `5000`.
6. Click **Start Listening**.
7. Confirm the status indicates that the Receiver is listening.

The bind address `0.0.0.0` means the server listens on available IPv4 network interfaces. The Sender must connect to Computer B's actual LAN IPv4 address.

### 9.4 Allow the TCP port through the firewall, if required

Only do this on a trusted private LAN. Follow your institution's or system administrator's policy.

**Windows Defender Firewall (GUI approach):**

1. Open **Windows Defender Firewall with Advanced Security**.
2. Select **Inbound Rules → New Rule**.
3. Select **Port → TCP**.
4. Enter local port `5000`.
5. Select **Allow the connection**.
6. Apply the rule to **Private** profile only, where appropriate.
7. Give it a clear name such as `Python Encryption Classroom TCP 5000`.
8. Remove/disable the temporary rule after the lab if it is no longer needed.

**Ubuntu with UFW (only if UFW is enabled and you are authorized to manage it):**

Restrict the rule to the trusted LAN subnet rather than opening the port to every source. Replace the example subnet with the actual private subnet used by your lab:

```bash
sudo ufw status
sudo ufw allow from 192.168.1.0/24 to any port 5000 proto tcp
```

After the lab, remove the corresponding rule if it is no longer required. Check the current rules first:

```bash
sudo ufw status numbered
```

Do not copy the example subnet blindly. Use the subnet appropriate to your network.

### 9.5 Send a message from Computer A

1. Open the project in PyCharm on Computer A.
2. Run `python main.py`.
3. Select the **Sender** tab.
4. Enter Computer B's real LAN IPv4 address in **Receiver IP address**.
5. Enter port `5000`.
6. Enter a shared secret key.
7. Enter a harmless test message.
8. Click **Encrypt & Send**.
9. Confirm the Sender status reports successful sending.

### 9.6 Decrypt on Computer B

1. Switch to the Receiver tab on Computer B.
2. Confirm the received ciphertext is displayed.
3. Enter exactly the same shared key used by the Sender.
4. Click **Decrypt Message**.
5. Compare the decrypted text with the original Sender message.
6. Record the result in `docs/TEST_PLAN.md` and save genuine screenshots.

### 9.7 Repeat across two operating systems

For example:
- Computer A: Windows — Sender.
- Computer B: Ubuntu Linux — Receiver.

Then, if possible, reverse the roles:
- Computer A: Windows — Receiver.
- Computer B: Ubuntu Linux — Sender.

Record actual OS versions, Python versions, IP addresses (mask them in any public report if appropriate), date, result and evidence. Do not state cross-OS compatibility has been demonstrated until the test has actually succeeded.

---

## 10. Capture and analyze traffic using Wireshark

Wireshark is a packet analyzer. It captures and displays network traffic; **the Python application performs the encryption**.

### 10.1 Prepare the capture

1. Install and open Wireshark on one of the computers.
2. Select the active Wi-Fi or Ethernet interface carrying the test traffic.
3. Start packet capture before sending a message.
4. Start the Receiver on Computer B.
5. Send a distinctive harmless message from Computer A, for example:

```text
NETWORK SECURITY CLASS DEMO 2026
```

6. Stop the capture after the message has been received.

### 10.2 Filter the TCP conversation

Use this Wireshark display filter:

```text
tcp.port == 5000
```

Press Enter to apply the filter.

### 10.3 Inspect the application data

1. Select a packet belonging to the Sender–Receiver TCP connection.
2. Right-click the packet.
3. Select **Follow → TCP Stream**.
4. Inspect the displayed application data.
5. Locate the JSON payload, algorithm identifier and ciphertext.
6. Confirm that the original plaintext message is not included as the transmitted message body.
7. Confirm that the shared secret key is not included in the payload.

### 10.4 Explain what you observe

You should be able to explain:

- Source IP address: the sending computer.
- Destination IP address: the receiving computer.
- TCP source and destination ports.
- TCP connection and packet exchange.
- Application JSON data.
- Ciphertext sent by the application.
- Why the key is not present in the packet.

The ciphertext is visible to Wireshark because this is not TLS. The demonstration proves that the application transforms the message before sending it; it does **not** prove modern, strong cryptographic protection.

### 10.5 Save genuine Wireshark evidence

Follow the detailed procedure in `docs/WIRESHARK_LAB.md`. Save real screenshots, for example:

```text
evidence/
├── 01-sender-encrypted.png
├── 02-wireshark-filtered-packets.png
├── 03-wireshark-follow-tcp-stream.png
├── 04-receiver-ciphertext.png
└── 05-receiver-decrypted.png
```

Create the `evidence/` directory yourself. Add only screenshots captured from your actual practical test. Do not edit packet contents or fabricate screenshots.

---

## 11. Run automated tests

From the project root (the folder containing `main.py`), run:

```bash
python -m unittest discover -s tests -v
```

On systems where the Python command is `python3`:

```bash
python3 -m unittest discover -s tests -v
```

The test runner should list the tests it discovers and report the final number of tests and failures/errors.

If tests fail:
1. Read the first traceback and identify the failing test.
2. Confirm the terminal is in the project root.
3. Confirm PyCharm is using the intended interpreter.
4. Check that the project files have not been renamed or moved.
5. Fix the underlying issue and rerun the full test command.
6. Record the actual output; do not copy expected output as if it were a real test result.

Automated unit tests do not replace GUI testing, two-computer integration testing or Wireshark inspection. Use `docs/TEST_PLAN.md` to record all of them separately.

---

## 12. Record evidence and complete the technical report

Before submission, collect:

- Sender GUI showing the entered message and ciphertext preview.
- Receiver GUI showing received ciphertext.
- Receiver GUI showing the decrypted plaintext.
- Wireshark filtered packet list.
- Wireshark Follow TCP Stream view.
- Automated test output.
- Evidence that the two endpoints used the two operating systems (record OS details in the report).
- Any failed tests and how they were resolved.

Complete `docs/TECHNICAL_REPORT_TEMPLATE.md` using your actual environment and results. The report should include:

1. Introduction and problem statement.
2. Objectives and requirements.
3. Tools and technologies.
4. System architecture.
5. Explanation of the substitution cipher.
6. Explanation of TCP socket communication and message framing.
7. Implementation details.
8. Automated and manual test results.
9. Wireshark observations with genuine screenshots.
10. Security limitations.
11. Conclusion and references.

Do not leave instructional placeholders in the final submitted report. Do not claim a test passed unless you performed it.

---

## 13. Prepare and deliver the presentation

Use `docs/PRESENTATION_GUIDE.md` to prepare an 8–10 slide presentation.

Be ready to demonstrate the following live:

1. Explain the assignment and project objectives.
2. Show the project structure in PyCharm.
3. Explain the Sender and Receiver GUI.
4. Start the Receiver on one computer.
5. Send a message from the other computer.
6. Show ciphertext before transmission and after reception.
7. Decrypt with the same shared key.
8. Open Wireshark and show the TCP filter and Follow TCP Stream.
9. Explain the captured ciphertext and visible network metadata.
10. Discuss tests, limitations and possible improvements.

Also read `docs/VIVA_QUESTIONS.md`. Be able to explain:
- What is encryption and decryption?
- What are plaintext and ciphertext?
- What is a substitution cipher?
- Why must both sides use the same key?
- What is a TCP socket?
- Why is TCP message framing needed?
- What does Wireshark do?
- Why can Wireshark see ciphertext?
- Why is this cipher not suitable for production security?
- What would be required to make a real secure messaging system?

Test the complete demonstration before the presentation. Keep genuine screenshots available in case the classroom network is unavailable.

---

## 14. Troubleshooting

| Problem | Possible cause | What to do |
|---|---|---|
| `python` command not found | Python not installed or PATH not configured | Install Python and enable PATH, or use `python3` / `py` |
| Tkinter window does not open | Tkinter missing or no desktop display | Test with `python -m tkinter`; install OS Tk package |
| PyCharm cannot import `secure_messenger` | Opened a file instead of project root | Open the folder containing `main.py` |
| Tests discover zero tests | Wrong working directory or test files missing | Run from project root and inspect `tests/` |
| Connection refused | Receiver is not listening or wrong IP/port | Start Receiver and verify destination |
| Connection timed out | Firewall, network isolation or wrong address | Check LAN, firewall and IP address |
| Sender uses `127.0.0.1` for remote host | Loopback points to the Sender computer itself | Enter Receiver's LAN IPv4 address |
| Receiver does not get message | Listener stopped or port mismatch | Start listener and use the same port |
| Address already in use | Another application uses port 5000 | Stop the other process or choose the same alternative port on both endpoints |
| Decrypted text is incorrect | Shared keys differ or ciphertext was altered | Enter the exact same key and resend |
| Wireshark shows no packets | Wrong interface or filter | Capture on active interface; verify traffic before applying filter |
| Firewall blocks connection | Inbound TCP traffic is blocked | Add a temporary private-LAN-only rule with authorization |

---

## 15. Security analysis and limitations

This project is an academic demonstration, not a production secure messenger.

1. **Classical substitution is weak:** A monoalphabetic substitution cipher preserves letter-frequency patterns and can be attacked using frequency analysis and other classical cryptanalysis.
2. **No TLS:** Network traffic is not protected by a modern authenticated encrypted transport.
3. **No peer authentication:** The application does not prove the identity of the Sender or Receiver.
4. **No message integrity/authentication:** The protocol does not use a cryptographic MAC or authenticated encryption to detect malicious modification.
5. **Shared-key handling:** Users must communicate the key through a separate trusted method. The application does not exchange keys securely.
6. **Metadata remains visible:** IP addresses, ports, timing and packet sizes can be observed.
7. **Controlled environment only:** Use harmless test data on a trusted lab network. Never transmit passwords, personal records or confidential data.

A real secure messaging system would require modern authenticated encryption, secure key establishment, identity verification, replay protection, robust protocol design and careful security review. Replacing the required classical cipher with a modern algorithm would change the educational requirement, so it should be treated as a separate extension rather than silently changing this assignment.

---

## 16. Final submission checklist

Use this checklist from the first setup step to the final presentation:

### Project setup
- [ ] Repository cloned or ZIP downloaded and extracted.
- [ ] Full project root opened in PyCharm.
- [ ] Python interpreter configured.
- [ ] Tkinter test window verified.
- [ ] Application starts with `python main.py`.

### Application functionality
- [ ] Sender GUI opens.
- [ ] Receiver GUI opens.
- [ ] Receiver can start and stop listening.
- [ ] Sender encrypts a harmless message.
- [ ] Ciphertext is displayed before sending.
- [ ] Receiver receives ciphertext.
- [ ] Same-key decryption restores the original message.
- [ ] Wrong-key test performed and result recorded.

### Network and operating systems
- [ ] Both computers are connected to the trusted LAN.
- [ ] Receiver LAN IP address identified.
- [ ] Receiver listens on the agreed TCP port.
- [ ] Firewall access configured narrowly if required.
- [ ] Sender connects using Receiver's LAN IP, not `127.0.0.1`.
- [ ] Message successfully transferred between two physical computers.
- [ ] Test performed across two operating systems.
- [ ] Actual OS/Python versions and results recorded.

### Wireshark
- [ ] Capture started before sending.
- [ ] Display filter `tcp.port == 5000` applied.
- [ ] TCP stream inspected.
- [ ] Ciphertext observed in application data.
- [ ] Original plaintext and shared key are not present in the transmitted JSON message body.
- [ ] Genuine screenshots saved.

### Testing and submission
- [ ] Automated tests executed and output recorded.
- [ ] Manual test plan completed with actual results.
- [ ] Technical report completed and placeholders removed.
- [ ] Presentation slides prepared.
- [ ] Live demonstration rehearsed.
- [ ] Viva questions reviewed.
- [ ] Limitations explained accurately.
- [ ] No fabricated screenshots or test results included.

---

## 17. Learning references

- Python documentation: https://docs.python.org/3/
- Python socket programming: https://docs.python.org/3/library/socket.html
- Python Tkinter: https://docs.python.org/3/library/tkinter.html
- Python unittest: https://docs.python.org/3/library/unittest.html
- Wireshark User's Guide: https://www.wireshark.org/docs/wsug_html_chunked/
- NIST Cryptographic Standards and Guidelines: https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines

---

## Academic integrity and project status

This repository provides the source code, implementation documentation, practical procedures, test plan and presentation guidance. Your final submission must be supported by tests and screenshots from your own environment.

**Do not mark the assignment 100% complete until the application has been demonstrated between two computers running two operating systems, the Wireshark capture has been inspected, and the technical report has been completed with genuine results.**
