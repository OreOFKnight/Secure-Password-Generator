import secrets as r
import customtkinter as ctk
import string as s
import pyperclip as pyC

def generatePassword():
    characters = s.ascii_letters + s.digits
    size = int(sizeSlider.get())

    if specialSwitch.get() == 1:
        characters += "@!#$*"

    final = []

    for i in range(size):
        final.append(r.choice(characters))

    return ''.join(final)

def showPassword():
    try:
        passwordToShow = generatePassword()
        resultPassword.configure(text=passwordToShow)
        resultLabel.configure(text="")
    except Exception:
        resultLabel.configure(text="Error generating password")

def copyPassword():
    try:
        passwordToCopy = resultPassword.cget("text")

        if not passwordToCopy:
            resultLabel.configure(text="Generate a password first!")
            return

        pyC.copy(passwordToCopy)
        resultLabel.configure(text="Password copied!")

    except Exception:
        resultLabel.configure(text="Error copying password")

def updateSizeLabel(value):
    sizeLabel.configure(text=f"Password Length: {int(value)}")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Secure Password Generator")
app.geometry("600x600")

title = ctk.CTkLabel(
    app,
    font=("Arial", 28),
    text="Secure Password Generator"
)

specialSwitch = ctk.CTkSwitch(
    app,
    font=("Arial", 18),
    text="Include Special Characters"
)

sizeLabel = ctk.CTkLabel(
    app,
    font=("Arial", 18),
    text="Password Length: 13"
)

sizeSlider = ctk.CTkSlider(
    app,
    from_=6,
    to=20,
    number_of_steps=14,
    command=updateSizeLabel
)

genButton = ctk.CTkButton(
    app,
    font=("Arial", 26),
    text="Generate Password",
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
    text="Copy Password",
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
specialSwitch.pack(pady=20)
sizeLabel.pack(pady=20)
sizeSlider.pack(pady=20)
genButton.pack(pady=20)
resultPassword.pack(pady=20)
copyButton.pack(pady=20)
resultLabel.pack(pady=20)

sizeSlider.set(13)

app.mainloop()
