import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import json
import time

class KeyEventLogger(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Keystroke Demonstration (In-App Only)")
        self.geometry("700x500")

        self.logging = False
        self.logs = []

        self._build_ui()

    def _build_ui(self):
        frm_top = ttk.Frame(self)
        frm_top.pack(fill="x", padx=10, pady=10)

        self.btn_start = ttk.Button(frm_top, text="Start", command=self.start_logging)
        self.btn_start.pack(side="left", padx=5)

        self.btn_stop = ttk.Button(frm_top, text="Stop", command=self.stop_logging, state="disabled")
        self.btn_stop.pack(side="left", padx=5)

        self.btn_clear = ttk.Button(frm_top, text="Clear", command=self.clear_logs)
        self.btn_clear.pack(side="left", padx=5)

        self.btn_save = ttk.Button(frm_top, text="Save", command=self.save_logs)
        self.btn_save.pack(side="right", padx=5)

        self.txt = tk.Text(self, wrap="none")
        self.txt.pack(fill="both", expand=True, padx=10, pady=10)

        # Bind key events to THIS window only
        self.bind("<KeyPress>", self.on_key_press)
        self.bind("<KeyRelease>", self.on_key_release)

        info = ttk.Label(self, text="Focus this window and type to see events (educational demo).")
        info.pack(pady=(0,10))

    def start_logging(self):
        self.logging = True
        self.btn_start.config(state="disabled")
        self.btn_stop.config(state="normal")
        self.append("Logging started...\n")

    def stop_logging(self):
        self.logging = False
        self.btn_start.config(state="normal")
        self.btn_stop.config(state="disabled")
        self.append("Logging stopped.\n")

    def clear_logs(self):
        self.logs.clear()
        self.txt.delete("1.0", tk.END)

    def save_logs(self):
        if not self.logs:
            messagebox.showinfo("Save", "No logs to save.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".json",
                                            filetypes=[("JSON", "*.json"), ("Text", "*.txt")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self.logs, f, indent=2)
            messagebox.showinfo("Saved", f"Saved to {path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_key_press(self, event):
        if not self.logging:
            return
        entry = {
            "event": "press",
            "key": event.keysym,
            "time": round(time.time(), 3)
        }
        self.logs.append(entry)
        self.append(f"[PRESS] {event.keysym}\n")

    def on_key_release(self, event):
        if not self.logging:
            return
        entry = {
            "event": "release",
            "key": event.keysym,
            "time": round(time.time(), 3)
        }
        self.logs.append(entry)
        self.append(f"[RELEASE] {event.keysym}\n")

    def append(self, text):
        self.txt.insert(tk.END, text)
        self.txt.see(tk.END)

if __name__ == "__main__":
    app = KeyEventLogger()
    app.mainloop()