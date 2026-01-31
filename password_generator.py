import tkinter as tk
from tkinter import messagebox
import random
import string

# -------- Password Logic --------
def generate_password():
    try:
        letters = int(entry_letters.get())
        digits = int(entry_digits.get())
        symbols = int(entry_symbols.get())

        if letters < 0 or digits < 0 or symbols < 0:
            raise ValueError

        chars = (
            random.choices(string.ascii_letters, k=letters) +
            random.choices(string.digits, k=digits) +
            random.choices("!@#$%^&*()_+-=.", k=symbols)
        )

        if not chars:
            messagebox.showwarning("Erreur", "Veuillez entrer des valeurs valides")
            return

        random.shuffle(chars)
        password = "".join(chars)

        result_label.config(text=password)

    except ValueError:
        messagebox.showerror("Erreur", "Veuillez entrer des nombres valides")

# -------- UI Setup --------
window = tk.Tk()
window.title("Password Generator")
window.geometry("420x360")
window.config(bg="#1e1e2f")

# Title
title = tk.Label(
    window,
    text="🔐 Password Generator",
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2f",
    fg="#ffffff"
)
title.pack(pady=20)

# Frame
frame = tk.Frame(window, bg="#2b2b3c", bd=0)
frame.pack(pady=10, padx=20, fill="both", expand=True)

def create_input(label_text):
    lbl = tk.Label(frame, text=label_text, bg="#2b2b3c", fg="white", font=("Segoe UI", 10))
    lbl.pack(pady=(12, 2))
    ent = tk.Entry(frame, font=("Segoe UI", 11), justify="center")
    ent.pack(ipady=4)
    return ent

entry_letters = create_input("Nombre de lettres")
entry_digits = create_input("Nombre de chiffres")
entry_symbols = create_input("Nombre de symboles")

# Button
generate_btn = tk.Button(
    frame,
    text="Générer le mot de passe",
    font=("Segoe UI", 11, "bold"),
    bg="#6c63ff",
    fg="white",
    activebackground="#574fe2",
    relief="flat",
    command=generate_password
)
generate_btn.pack(pady=20, ipadx=10, ipady=6)

# Result
result_label = tk.Label(
    window,
    text="",
    font=("Consolas", 14, "bold"),
    bg="#1e1e2f",
    fg="#00ffcc"
)
result_label.pack(pady=10)

window.mainloop()
