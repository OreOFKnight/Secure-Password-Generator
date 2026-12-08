import random as r
import customtkinter as ctk
import string as s
import pyperclip as pyC

def generatePassword():
    letters = r.choices(s.ascii_letters, k=10)
    digits = r.choices(s.digits, k=5)
    special = r.choices("@!#$*", k=5)

    final = letters + digits + special
    r.shuffle(final)

    return ''.join(final)

def showPassword():
    try:
        passwordToShow = generatePassword()
        resultPassword.configure(text=passwordToShow)
        resultLabel.configure(text="")
    except Exception:
        resultLabel.configure(text=f"Erro ao gerar senha")

def copyPassword():
    try:
        passwordToCopy = resultPassword.cget("text")

        if not passwordToCopy:
            resultLabel.configure(text="Gere uma senha primeiro!")
            return

        pyC.copy(passwordToCopy)
        resultLabel.configure(text="Senha copiada!")

    except Exception:
        resultLabel.configure(text=f"Erro ao copiar senha")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Secure Password Generator")
app.geometry("600x400")

title = ctk.CTkLabel(
    app,
    font=("Arial", 28),
    text="Secure Password Generator"
)

genButton = ctk.CTkButton(
    app,
    font=("Arial", 26),
    text="Gerar Senha",
    width=130,
    height=40,
    corner_radius=10,
    command=showPassword
)

resultPassword = ctk.CTkLabel(
    app,
    font=("Arial", 26),
    text=""
)

copyButton = ctk.CTkButton(
    app,
    font=("Arial", 26),
    text="Copiar Senha",
    width=130,
    height=40,
    corner_radius=10,
    command=copyPassword
)

resultLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text=""
)

title.pack(pady=20)
genButton.pack(pady=20)
resultPassword.pack(pady=20)
copyButton.pack(pady=20)
resultLabel.pack(pady=20)

app.mainloop()
