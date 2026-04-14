import tkinter as tk
import random
from threading import Thread
import time
from shared import set_ui, get_ui


class AuraUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AURA AI")
        self.root.geometry("900x650")
        self.root.configure(bg="#020c1b")

        self.is_listening = False
        self.particles = []

        self.title = tk.Label(root, text="AURA", font=("Helvetica", 34, "bold"), fg="#4cc9f0", bg="#020c1b")
        self.title.pack(pady=10)

        self.banner = tk.Label(root, text="💤 SLEEPING", font=("Helvetica", 18, "bold"), fg="#888888", bg="#020c1b")
        self.banner.pack(pady=2)

        self.status = tk.Label(root, text="Idle", font=("Helvetica", 12), fg="white", bg="#020c1b")
        self.status.pack(pady=2)

        self.canvas = tk.Canvas(root, width=400, height=220, bg="#020c1b", highlightthickness=0)
        self.canvas.pack()

        self.orb = self.canvas.create_oval(150, 50, 250, 150, fill="#4cc9f0", outline="")

        self.wave_bars = []
        for i in range(30):
            bar = self.canvas.create_rectangle(20 + i*12, 185, 25 + i*12, 185, fill="#4cc9f0", outline="")
            self.wave_bars.append(bar)

        for _ in range(40):
            x = random.randint(0, 400)
            y = random.randint(0, 220)
            p = self.canvas.create_oval(x, y, x+3, y+3, fill="#4cc9f0", outline="")
            self.particles.append((p, random.uniform(0.5, 1.5)))

        self.subtitle = tk.Label(root, text="", font=("Helvetica", 12), fg="white", bg="#020c1b")
        self.subtitle.pack(pady=5)

        self.chat_box = tk.Text(root, height=8, width=80, bg="#0a192f", fg="white", font=("Consolas", 10))
        self.chat_box.pack(pady=5)

        self.start_btn = tk.Button(
            root,
            text="Start Assistant",
            command=self.start_assistant,
            bg="#4cc9f0",
            fg="black",
            font=("Helvetica", 12, "bold"),
            relief="flat",
            padx=20,
            pady=5
        )
        self.start_btn.pack(pady=8)

        self.animate_orb()
        self.animate_wave()
        self.animate_particles()
        self.glow_effect()

    def start_assistant(self):
        print("🔥 Start button clicked")

        self.add_chat("🔵 Aura Started...")
        self.update_status("🎤 Waiting for wake word...")
        self.update_subtitle("Say: Hey Aura")
        self.start_btn.config(text="🟢 Running", state="disabled")

        # ✅ Save UI to shared module
        set_ui(self)
        print("🔥 UI SET DONE in shared.py")

        def run_main():
            time.sleep(0.5)
            from main import main
            main()

        t = Thread(target=run_main)
        t.daemon = True
        t.start()

        print("🔥 MAIN THREAD STARTED")

    def update_status(self, text):
        def _update():
            self.status.config(text=text)

            if "Listening" in text or "Executing" in text or "Thinking" in text:
                self.is_listening = True
            else:
                self.is_listening = False

            if "wake word" in text.lower():
                self.banner.config(text="💤 WAITING... say Hey Aura", fg="#888888")
                self._set_bg("#020c1b")
            elif "Listening" in text:
                self.banner.config(text="🎤 LISTENING...", fg="#00ff99")
                self._set_bg("#001a0d")
            elif "Thinking" in text:
                self.banner.config(text="🧠 THINKING...", fg="#ffaa00")
                self._set_bg("#1a0d00")
            elif "Executing" in text:
                self.banner.config(text="⚡ EXECUTING...", fg="#4cc9f0")
                self._set_bg("#00101a")
            elif "Stopped" in text or "wake" in text.lower():
                self.banner.config(text="💤 SLEEPING", fg="#888888")
                self._set_bg("#020c1b")

        self.root.after(0, _update)

    def _set_bg(self, color):
        self.root.configure(bg=color)
        for widget in [self.title, self.banner, self.status, self.subtitle]:
            widget.config(bg=color)
        self.canvas.config(bg=color)

    def update_subtitle(self, text):
        self.root.after(0, lambda: self.subtitle.config(text=f"🎤 {text}"))

    def add_chat(self, text):
        friendly_map = {
            "type_text": "Typing...",
            "open_app": "Opening application...",
            "close_app": "Closing application...",
            "search_web": "Searching internet...",
            "read_text": "Reading content...",
            "copy_text": "Copying...",
            "paste_text": "Pasting...",
            "select_text": "Selecting...",
            "get_time": "Fetching time..."
        }

        for key in friendly_map:
            if key in text:
                text = "AI: " + friendly_map[key]

        def update():
            self.chat_box.insert(tk.END, text + "\n")
            self.chat_box.see(tk.END)

        self.root.after(0, update)

    def animate_orb(self):
        if self.is_listening:
            size = random.randint(90, 130)
            color = "#00ff99"
        else:
            size = random.randint(70, 90)
            color = "#1b6ca8"

        self.canvas.coords(self.orb, 200 - size//2, 100 - size//2, 200 + size//2, 100 + size//2)
        self.canvas.itemconfig(self.orb, fill=color)
        self.root.after(120, self.animate_orb)

    def glow_effect(self):
        if self.is_listening:
            self.canvas.itemconfig(self.orb, outline="#00ff99", width=6)
        else:
            self.canvas.itemconfig(self.orb, outline="", width=0)
        self.root.after(150, self.glow_effect)

    def animate_wave(self):
        for bar in self.wave_bars:
            height = random.randint(20, 100) if self.is_listening else random.randint(3, 12)
            x1, y1, x2, y2 = self.canvas.coords(bar)
            self.canvas.coords(bar, x1, 185 - height, x2, 185)
        self.root.after(80, self.animate_wave)

    def animate_particles(self):
        for particle, speed in self.particles:
            x1, y1, x2, y2 = self.canvas.coords(particle)
            y1 -= speed
            y2 -= speed
            if y2 < 0:
                y1 = 220
                y2 = 223
            self.canvas.coords(particle, x1, y1, x2, y2)
        self.root.after(50, self.animate_particles)


if __name__ == "__main__":
    root = tk.Tk()
    app = AuraUI(root)
    root.mainloop()