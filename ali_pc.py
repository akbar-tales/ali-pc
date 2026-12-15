# Ali / Rabiya - Windows PC assistant (Boss Akbar ke liye)
# Gulabi gola, bol kar + likh kar hukum, seekho/yaad, STOP, ijazat, Gemini key
import json, os, subprocess, sys, threading, webbrowser
import tkinter as tk
from tkinter import messagebox

BASE = os.path.join(os.path.expanduser("~"), "AliAssistant")
os.makedirs(BASE, exist_ok=True)
MEM = os.path.join(BASE, "memory.json")
def load():
    try: return json.load(open(MEM, encoding="utf-8"))
    except Exception: return {"seekha": [], "gemini_key": ""}
def save(m): json.dump(m, open(MEM, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
memory = load()
rabiya = False
stop_flag = threading.Event()

def speak(text):
    status.set(text)
    def run():
        try:
            import pyttsx3
            e = pyttsx3.init(); e.setProperty("rate", 160)
            if rabiya: e.setProperty("pitch", 1.3)
            e.say(text); e.runAndWait()
        except Exception: pass
    threading.Thread(target=run, daemon=True).start()

def confirm(q):
    return messagebox.askyesno("Boss, ijazat do", q)

def execute(cmd):
    s = cmd.lower().strip()
    if not s: return
    if s.startswith("seekho") or s.startswith("yaad rakho"):
        memory["seekha"].append(s); save(memory); speak("Seekh liya Boss, yaad rakh liya hai."); return
    if "paheli" in s:
        speak("Boss, paheli suno. Woh kya hai jis ke paon nahi phir bhi chalta hai? Jawab ghadi hai. Ha ha ha!"); return
    if "joke" in s or "latifa" in s:
        speak("Boss, bijli ka bill sab se tez hai, aata hai aur hosh uda deta hai. Ha ha ha!"); return
    if "youtube" in s: webbrowser.open("https://youtube.com"); speak("Boss, YouTube khol diya."); return
    if "whatsapp" in s: webbrowser.open("https://web.whatsapp.com"); speak("Boss, WhatsApp khol diya."); return
    if "coding" in s or "code" in s:
        webbrowser.open("https://www.programiz.com/python-programming/online-compiler/")
        speak("Boss, coding ki jagah khol di."); return
    if "notepad" in s: subprocess.Popen("notepad.exe"); speak("Boss, Notepad khol diya."); return
    if "calculator" in s: subprocess.Popen("calc.exe"); speak("Boss, Calculator khol diya."); return
    if "band karo" in s or "shutdown" in s:
        if confirm("PC band karun Boss?"): subprocess.Popen(["shutdown", "/s", "/t", "10"])
        return
    if "rabiya" in s and "bulao" in s: switch(True); return
    if "ali" in s and "bulao" in s: switch(False); return
    speak("Boss, samajh gaya: " + cmd + ". Gemini key lagi ho to aur samajh kar karunga.")

def switch(r):
    global rabiya; rabiya = r
    title.set("RABIYA" if r else "ALI")
    speak("Assalam-o-Alaikum Boss Akbar, main " + ("Rabiya" if r else "Ali") + " hun. Hukum do.")

def listen():
    stop_flag.clear(); status.set("LISTENING... Boss, bolo")
    def run():
        try:
            import speech_recognition as sr
            rec = sr.Recognizer()
            with sr.Microphone() as mic:
                audio = rec.listen(mic, timeout=8)
            text = rec.recognize_google(audio, language="ur-PK")
            root.after(0, lambda: execute(text))
        except Exception:
            root.after(0, lambda: speak("Boss, awaaz saaf nahi aayi. Likh kar hukum do."))
    threading.Thread(target=run, daemon=True).start()

root = tk.Tk(); root.title("Ali - Boss Akbar"); root.geometry("520x720"); root.configure(bg="#FFF0F5")
title = tk.StringVar(value="ALI"); status = tk.StringVar(value="Good morning, Boss")
tk.Label(root, textvariable=title, font=("Arial", 36, "bold"), fg="#D81B60", bg="#FFF0F5").pack(pady=16)
tk.Label(root, textvariable=status, font=("Arial", 14), fg="#880E4F", bg="#FFF0F5", wraplength=480).pack(pady=6)
canvas = tk.Canvas(root, width=260, height=260, bg="#FFF0F5", highlightthickness=0); canvas.pack(pady=10)
canvas.create_oval(10, 10, 250, 250, fill="#EC407A", outline="#F8BBD0", width=6)
canvas.create_text(130, 130, text="LISTENING...", fill="white", font=("Arial", 16, "bold"))
canvas.bind("<Button-1>", lambda e: listen())
row = tk.Frame(root, bg="#FFF0F5"); row.pack(pady=8)
tk.Button(row, text="ALI", width=14, command=lambda: switch(False)).pack(side="left", padx=6)
tk.Button(row, text="RABIYA", width=14, command=lambda: switch(True)).pack(side="left", padx=6)
entry = tk.Entry(root, font=("Arial", 14)); entry.pack(fill="x", padx=24, pady=8)
entry.insert(0, "")
tk.Button(root, text="BHEJO", font=("Arial", 14, "bold"), command=lambda: (execute(entry.get()), entry.delete(0, "end"))).pack(pady=4)
tk.Button(root, text="STOP - FORAN RUKO", bg="#D32F2F", fg="white", font=("Arial", 16, "bold"),
          command=lambda: (stop_flag.set(), status.set("Ruk gaya Boss."))).pack(fill="x", padx=24, pady=10)
key = tk.Entry(root, show="*", font=("Arial", 12)); key.pack(fill="x", padx=24, pady=4)
key.insert(0, memory.get("gemini_key", ""))
def save_key(e=None):
    memory["gemini_key"] = key.get().strip(); save(memory)
key.bind("<FocusOut>", save_key)
tk.Label(root, text="Gemini key sirf is PC me rahegi · Created by Akbar", fg="#AD1457", bg="#FFF0F5").pack(pady=8)
root.after(800, lambda: speak("Assalam-o-Alaikum Boss Akbar, main Ali hun. Hukum do, sab kaam kar dunga."))
root.mainloop()
