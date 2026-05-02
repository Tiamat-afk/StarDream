import tkinter as tk
from PIL import Image, ImageTk
import os

# ---------------- LOGIQUE ASSISTANT ----------------
def execute(text):
    text = text.lower().strip()

    if text == "chrome":
        return "Ouverture de Chrome...", lambda: os.system("start chrome")

    if text == "youtube":
        return "Ouverture de YouTube...", lambda: os.system("start chrome https://youtube.com")

    if text.startswith("yt "):
        query = text.replace("yt ", "")
        return f"Recherche YouTube : {query}", lambda: os.system(
            f"start chrome https://www.youtube.com/results?search_query={query}"
        )

    if text == "fichiers":
        return "Ouverture des fichiers...", lambda: os.system("explorer")

    if text == "code":
        return "Ouverture VS Code...", lambda: os.system("code")

    return "Commande inconnue", None


# ---------------- INTERFACE ----------------
window = tk.Tk()
window.title("StarDream")
window.geometry("500x450")
window.configure(bg="black")

# ---------------- CHAT ----------------
chat_frame = tk.Frame(window, bg="black")
chat_frame.pack(expand=True, fill="both", padx=10, pady=10)

chat = tk.Text(chat_frame, bg="#1e1e1e", fg="#cabbc2")
chat.pack(expand=True, fill="both")

# ---------------- IMAGE (NORMAL + ACTIVE) ----------------
img_normal = Image.open(r"C:\StarDream\image.png").resize((120, 120))
img_normal = ImageTk.PhotoImage(img_normal)

img_active = Image.open(r"C:\StarDream\st_extra_large_507x507-pad_600x600_f8f8f8-removebg-preview.png").resize((120, 120))
img_active = ImageTk.PhotoImage(img_active)

image_label = tk.Label(chat_frame, image=img_normal, bg="#1e1e1e", borderwidth=0)
image_label.place(relx=1.0, rely=1.0, x=-10, y=-10, anchor="se")

# ---------------- CHANGER IMAGE ----------------
def set_active():
    image_label.config(image=img_active)

def set_normal():
    image_label.config(image=img_normal)

# ---------------- ENVOI MESSAGE ----------------
def send():
    user = entry.get()
    entry.delete(0, tk.END)

    if not user:
        return

    chat.insert(tk.END, "Toi : " + user + "\n")

    # 🔵 image active pendant réponse
    set_active()

    response, action = execute(user)

    chat.insert(tk.END, "StarDream : " + response + "\n\n")
    chat.see(tk.END)

    if action:
        action()

    # ⏱️ retour image normale après 10s
    window.after(5000, set_normal)


# ---------------- BARRE DU BAS ----------------
bottom_frame = tk.Frame(window, bg="#1e1e1e")
bottom_frame.pack(side="bottom", fill="x")

entry = tk.Entry(
    bottom_frame,
    bg="#333",
    fg="white",
    insertbackground="white"
)
entry.pack(side="left", fill="x", expand=True, padx=5, pady=5)

button = tk.Button(
    bottom_frame,
    text="Envoyer",
    command=send,
    bg="#caaebc",
    fg="black",
    width=10
)
button.pack(side="right", padx=5, pady=5)

entry.focus()
window.mainloop()