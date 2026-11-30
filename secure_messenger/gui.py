"""Tkinter GUI with separate Sender and Receiver tabs."""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import ttk, messagebox

from .cipher import encrypt, decrypt
from .network import ReceiverServer, send_ciphertext, DEFAULT_PORT


class MessengerApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Python Network Encryption System")
        self.root.geometry("900x700")
        self.root.minsize(760, 600)
        self.server: ReceiverServer | None = None
        self.latest_ciphertext = ""
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        ttk.Label(root, text="NETWORK ENCRYPTION & DECRYPTION",
                  font=("Segoe UI", 16, "bold")).pack(pady=(14, 4))
        ttk.Label(root, text="Educational demonstration • TCP/IP • Classical substitution cipher").pack(pady=(0, 12))
        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=14, pady=10)
        self.sender_tab = ttk.Frame(self.tabs, padding=16)
        self.receiver_tab = ttk.Frame(self.tabs, padding=16)
        self.tabs.add(self.sender_tab, text="Sender")
        self.tabs.add(self.receiver_tab, text="Receiver")
        self._build_sender()
        self._build_receiver()
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def _label_entry(self, parent, label, variable, row, show=None):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=7)
        entry = ttk.Entry(parent, textvariable=variable, show=show, width=54)
        entry.grid(row=row, column=1, sticky="ew", pady=7)
        return entry

    def _build_sender(self):
        frame = self.sender_tab
        frame.columnconfigure(1, weight=1)
        self.sender_host = tk.StringVar(value="127.0.0.1")
        self.sender_port = tk.StringVar(value=str(DEFAULT_PORT))
        self.sender_key = tk.StringVar()
        self._label_entry(frame, "Receiver IP address:", self.sender_host, 0)
        self._label_entry(frame, "Receiver TCP port:", self.sender_port, 1)
        self._label_entry(frame, "Shared secret key:", self.sender_key, 2, show="•")
        ttk.Label(frame, text="Plaintext message:").grid(row=3, column=0, sticky="nw", pady=7)
        self.plaintext_box = tk.Text(frame, height=7, wrap="word")
        self.plaintext_box.grid(row=3, column=1, sticky="nsew", pady=7)
        ttk.Button(frame, text="Encrypt & Send", command=self.send_message).grid(row=4, column=1, sticky="w", pady=10)
        ttk.Label(frame, text="Ciphertext preview:").grid(row=5, column=0, sticky="nw", pady=7)
        self.cipher_preview = tk.Text(frame, height=6, wrap="word", state="disabled")
        self.cipher_preview.grid(row=5, column=1, sticky="nsew", pady=7)
        self.sender_status = tk.StringVar(value="Ready. Start the Receiver before sending.")
        ttk.Label(frame, textvariable=self.sender_status, wraplength=650).grid(row=6, column=0, columnspan=2, sticky="w", pady=8)

    def _build_receiver(self):
        frame = self.receiver_tab
        frame.columnconfigure(1, weight=1)
        self.bind_host = tk.StringVar(value="0.0.0.0")
        self.receiver_port = tk.StringVar(value=str(DEFAULT_PORT))
        self.receiver_key = tk.StringVar()
        self._label_entry(frame, "Bind address:", self.bind_host, 0)
        self._label_entry(frame, "TCP port:", self.receiver_port, 1)
        ttk.Button(frame, text="Start Listening", command=self.start_server).grid(row=2, column=1, sticky="w", pady=8)
        ttk.Button(frame, text="Stop Listening", command=self.stop_server).grid(row=2, column=1, sticky="e", pady=8)
        ttk.Label(frame, text="Received ciphertext:").grid(row=3, column=0, sticky="nw", pady=7)
        self.received_box = tk.Text(frame, height=7, wrap="word", state="disabled")
        self.received_box.grid(row=3, column=1, sticky="nsew", pady=7)
        self._label_entry(frame, "Shared secret key:", self.receiver_key, 4, show="•")
        ttk.Button(frame, text="Decrypt Message", command=self.decrypt_message).grid(row=5, column=1, sticky="w", pady=9)
        ttk.Label(frame, text="Decrypted plaintext:").grid(row=6, column=0, sticky="nw", pady=7)
        self.decrypted_box = tk.Text(frame, height=7, wrap="word", state="disabled")
        self.decrypted_box.grid(row=6, column=1, sticky="nsew", pady=7)
        self.receiver_status = tk.StringVar(value="Not listening.")
        ttk.Label(frame, textvariable=self.receiver_status, wraplength=650).grid(row=7, column=0, columnspan=2, sticky="w", pady=8)

    @staticmethod
    def _set_text(widget: tk.Text, value: str):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.configure(state="disabled")

    def send_message(self):
        plaintext = self.plaintext_box.get("1.0", "end-1c")
        key = self.sender_key.get()
        host = self.sender_host.get().strip()
        if not plaintext:
            messagebox.showwarning("Missing message", "Enter a message to send.")
            return
        if not key:
            messagebox.showwarning("Missing key", "Enter the shared secret key.")
            return
        try:
            port = int(self.sender_port.get())
            if not 1 <= port <= 65535:
                raise ValueError
            ciphertext = encrypt(plaintext, key)
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Invalid input", str(exc) or "Port must be 1–65535.")
            return
        self._set_text(self.cipher_preview, ciphertext)
        self.sender_status.set("Encrypting and connecting…")
        def worker():
            try:
                send_ciphertext(host, port, ciphertext)
                result = "Message sent successfully. Only ciphertext was sent."
            except (OSError, ValueError) as exc:
                result = f"Send failed: {exc}"
            self.root.after(0, lambda: self.sender_status.set(result))
        threading.Thread(target=worker, daemon=True).start()

    def start_server(self):
        try:
            port = int(self.receiver_port.get())
            if not 1 <= port <= 65535:
                raise ValueError("Port must be between 1 and 65535.")
            server = ReceiverServer(
                self.bind_host.get().strip(), port,
                on_message=lambda packet: self.root.after(0, self._on_message, packet),
                on_error=lambda error: self.root.after(0, lambda: self.receiver_status.set(f"Network error: {error}")),
            )
            server.start()
            self.server = server
            self.receiver_status.set(f"Listening on {self.bind_host.get()}:{port}")
        except (OSError, ValueError) as exc:
            messagebox.showerror("Receiver error", str(exc))

    def _on_message(self, packet):
        self.latest_ciphertext = packet["ciphertext"]
        self._set_text(self.received_box, self.latest_ciphertext)
        self.receiver_status.set("Encrypted message received. Enter the shared key and decrypt.")

    def decrypt_message(self):
        if not self.latest_ciphertext:
            messagebox.showwarning("No message", "No ciphertext has been received yet.")
            return
        key = self.receiver_key.get()
        if not key:
            messagebox.showwarning("Missing key", "Enter the shared secret key.")
            return
        try:
            plaintext = decrypt(self.latest_ciphertext, key)
            self._set_text(self.decrypted_box, plaintext)
            self.receiver_status.set("Decryption completed. Verify the result against the Sender.")
        except (ValueError, TypeError) as exc:
            messagebox.showerror("Decryption error", str(exc))

    def stop_server(self):
        if self.server:
            self.server.stop()
            self.server = None
        self.receiver_status.set("Not listening.")

    def close(self):
        self.stop_server()
        self.root.destroy()


def run_app():
    root = tk.Tk()
    MessengerApp(root)
    root.mainloop()
