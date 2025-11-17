import tkinter as tk
from tkinter import ttk, messagebox
from googletrans import Translator, LANGUAGES
from PIL import Image, ImageTk
from gtts import gTTS
from playsound import playsound
import os

# ---------------------- MAIN WINDOW ----------------------
root = tk.Tk()
root.title("Language Translator")
root.geometry("950x550")
root.config(bg="#f5f7fa")
root.resizable(False, False)

# ---------------------- BACKGROUND ------------------------
try:
    bg_image = Image.open("bg.jpg")  # Optional background image (same folder)
    bg_image = bg_image.resize((950, 550))
    bg_photo = ImageTk.PhotoImage(bg_image)
    bg_label = tk.Label(root, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except:
    pass

# ---------------------- TITLE BAR -------------------------
header = tk.Label(root, text="Language Translator",
                  font=("Poppins", 22, "bold"),
                  bg="#1565C0", fg="white", pady=12)
header.pack(fill="x")

# ---------------------- TRANSLATOR SETUP ------------------
translator = Translator()

# Mapping language codes & names
languages = LANGUAGES
language_names = list(languages.values())  # english, hindi, marathi, etc.

# ---------------------- LANGUAGE SELECTION ----------------
tk.Label(root, text="From Language:", font=("Poppins", 11), bg="#f5f7fa").place(x=120, y=90)
tk.Label(root, text="To Language:", font=("Poppins", 11), bg="#f5f7fa").place(x=560, y=90)

from_lang = ttk.Combobox(root, values=language_names, width=25, font=("Poppins", 10))
from_lang.set("english")
from_lang.place(x=250, y=90)

to_lang = ttk.Combobox(root, values=language_names, width=25, font=("Poppins", 10))
to_lang.set("hindi")
to_lang.place(x=670, y=90)

# ---------------------- TEXT BOXES -------------------------
text_from = tk.Text(root, width=40, height=10, font=("Poppins", 12),
                    wrap="word", bd=3, relief="ridge")
text_from.place(x=70, y=150)

text_to = tk.Text(root, width=40, height=10, font=("Poppins", 12),
                  wrap="word", bd=3, relief="ridge")
text_to.place(x=520, y=150)

# ---------------------- FUNCTIONS --------------------------

# Convert language name to code
def get_lang_code(language_name):
    for code, name in languages.items():
        if name == language_name:
            return code
    return "en"  # default fallback

def translate_text():
    try:
        src_lang_name = from_lang.get()
        dest_lang_name = to_lang.get()

        src_code = get_lang_code(src_lang_name)
        dest_code = get_lang_code(dest_lang_name)

        text = text_from.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter text to translate.")
            return

        translated = translator.translate(text, src=src_code, dest=dest_code)
        text_to.delete("1.0", "end")
        text_to.insert("1.0", translated.text)

    except Exception as e:
        messagebox.showerror("Translation Error", f"Error: {e}")

def speak_text():
    try:
        text = text_to.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showinfo("Info", "No translated text to speak.")
            return

        lang_code = get_lang_code(to_lang.get())

        tts = gTTS(text=text, lang=lang_code)
        tts.save("temp.mp3")
        playsound("temp.mp3")
        os.remove("temp.mp3")

    except Exception as e:
        messagebox.showerror("Speech Error", f"Error: {e}")

def clear_text():
    text_from.delete("1.0", "end")
    text_to.delete("1.0", "end")

# ---------------------- BUTTON STYLES -----------------------
style = ttk.Style()
style.configure("Rounded.TButton", font=("Poppins", 11, "bold"), padding=8)

# Hover effect
def on_enter(e):
    e.widget.config(style="Hover.TButton")

def on_leave(e):
    e.widget.config(style="Rounded.TButton")

style.configure("Hover.TButton", background="#1976D2")

# Buttons
translate_btn = ttk.Button(root, text="🔁 Translate", style="Rounded.TButton", command=translate_text)
translate_btn.place(x=420, y=440)
translate_btn.bind("<Enter>", on_enter)
translate_btn.bind("<Leave>", on_leave)

clear_btn = ttk.Button(root, text="🧹 Clear", style="Rounded.TButton", command=clear_text)
clear_btn.place(x=290, y=440)
clear_btn.bind("<Enter>", on_enter)
clear_btn.bind("<Leave>", on_leave)

speak_btn = ttk.Button(root, text="🔊 Speak", style="Rounded.TButton", command=speak_text)
speak_btn.place(x=560, y=440)
speak_btn.bind("<Enter>", on_enter)
speak_btn.bind("<Leave>", on_leave)

# ---------------------- FOOTER ------------------------------
footer = tk.Label(root, text="Developed by Snehal Chalawadi | Internship Project",
                  font=("Poppins", 10, "italic"),
                  bg="#1565C0", fg="white", pady=8)
footer.pack(side="bottom", fill="x")

root.mainloop()
