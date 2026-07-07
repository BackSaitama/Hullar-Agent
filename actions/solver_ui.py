import tkinter as tk
from tkinter import messagebox, scrolledtext
import json
import os
import threading
from pathlib import Path
import sys

# HULLAR kök dizinini ekle
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from agent.llm import AgentLLM
import pyperclip
import mss
from PIL import Image
import io
import base64

CONFIG_FILE = ROOT / "data" / "solver_config.json"
DEFAULT_PROMPT = "Sen bir sınav asistanısın. Ekrandaki soruyu analiz et ve doğru cevabı bul. Sadece cevabı ve kısa bir açıklama ver."

def load_config():
    if CONFIG_FILE.exists():
        try:
            return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"system_prompt": DEFAULT_PROMPT}

def save_config(config):
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")

class SolverUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HULLAR Soru Çözücü")
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.9)
        self.root.overrideredirect(True) # Çerçevesiz pencere
        self.root.configure(bg="#1e1e2e")

        # Ekranın üst ortasına yerleştir
        sw = self.root.winfo_screenwidth()
        w, h = 160, 40
        x = (sw - w) // 2
        y = 0  # Tam üst sınır
        self.root.geometry(f"{w}x{h}+{x}+{y}")

        self.config = load_config()
        self.llm = AgentLLM()

        # UI Elemanları
        self.frame = tk.Frame(self.root, bg="#1e1e2e", highlightbackground="#3b82f6", highlightthickness=1)
        self.frame.pack(fill="both", expand=True)

        self.btn_solve = tk.Button(self.frame, text="🔍 ÇÖZ", command=self.solve_thread,
                                   bg="#3b82f6", fg="white", font=("Segoe UI", 9, "bold"),
                                   relief="flat", padx=5)
        self.btn_solve.pack(side="left", padx=5, pady=5)

        self.btn_prompt = tk.Button(self.frame, text="⚙️", command=self.open_prompt_editor,
                                    bg="#44475a", fg="white", font=("Segoe UI", 9),
                                    relief="flat", padx=5)
        self.btn_prompt.pack(side="left", padx=2)

        self.btn_close = tk.Button(self.frame, text="✕", command=self.root.destroy,
                                   bg="#ff5555", fg="white", font=("Segoe UI", 9),
                                   relief="flat", padx=5)
        self.btn_close.pack(side="left", padx=5)

        # Sürükleme özelliği
        self.frame.bind("<Button-1>", self.start_move)
        self.frame.bind("<B1-Motion>", self.do_move)

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def solve_thread(self):
        self.btn_solve.config(text="...", state="disabled")
        threading.Thread(target=self.solve, daemon=True).start()

    def solve(self):
        try:
            # Ekran görüntüsü al
            with mss.mss() as sct:
                mon = sct.monitors[1]
                shot = sct.grab(mon)
                img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

            # Geçici dosyaya kaydet
            temp_path = ROOT / "data" / "temp_solver.png"
            img.save(temp_path)

            # AI'ya sor
            prompt = self.config.get("system_prompt", DEFAULT_PROMPT)
            answer = self.llm.ask_vision("Lütfen ekrandaki soruyu çöz.", str(temp_path), system=prompt)

            if answer:
                pyperclip.copy(answer)
                self.show_status("Cevap kopyalandı!")
            else:
                self.show_status("Cevap alınamadı.")

            # Temizlik
            if temp_path.exists():
                temp_path.unlink()

        except Exception as e:
            self.show_status(f"Hata: {str(e)[:20]}")
        finally:
            self.root.after(0, lambda: self.btn_solve.config(text="🔍 ÇÖZ", state="normal"))

    def show_status(self, msg):
        def _show():
            lbl = tk.Label(self.root, text=msg, bg="#50fa7b", fg="#282a36", font=("Segoe UI", 8))
            lbl.place(x=0, y=35, relwidth=1)
            self.root.after(2000, lbl.destroy)
        self.root.after(0, _show)

    def open_prompt_editor(self):
        editor = tk.Toplevel(self.root)
        editor.title("AI Zekasını Düzenle")
        editor.geometry("400x300")
        editor.attributes("-topmost", True)
        editor.configure(bg="#282a36")

        tk.Label(editor, text="AI Prompt (Zeka Talimatı):", bg="#282a36", fg="white", font=("Segoe UI", 10, "bold")).pack(pady=10)

        txt_area = scrolledtext.ScrolledText(editor, wrap=tk.WORD, width=40, height=10, bg="#44475a", fg="white", insertbackground="white")
        txt_area.pack(padx=10, pady=5)
        txt_area.insert(tk.END, self.config.get("system_prompt", DEFAULT_PROMPT))

        def save():
            new_prompt = txt_area.get("1.0", tk.END).strip()
            self.config["system_prompt"] = new_prompt
            save_config(self.config)
            editor.destroy()
            self.show_status("Prompt kaydedildi!")

        tk.Button(editor, text="KAYDET", command=save, bg="#50fa7b", fg="#282a36", font=("Segoe UI", 10, "bold")).pack(pady=10)

def run_ui():
    app = SolverUI()
    app.root.mainloop()

if __name__ == "__main__":
    run_ui()
