import os
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import qrcode

# Create folder for generated QR codes
os.makedirs("generated", exist_ok=True)

# Global variable to store current image path
current_file = None

# ---------------- Generate QR ---------------- #
def generate_qr():
    global current_file

    url = url_entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a URL.")
        return

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    current_file = "generated/temp_qr.png"
    img.save(current_file)

    preview = Image.open(current_file)
    preview = preview.resize((250, 250))

    photo = ImageTk.PhotoImage(preview)

    image_label.config(image=photo)
    image_label.image = photo


# ---------------- Window ---------------- #

root = tk.Tk()
root.title("QR Code Generator")
root.geometry("500x600")
root.resizable(False, False)

title = ttk.Label(
    root,
    text="QR Code Generator",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

ttk.Label(root, text="Enter URL").pack()

url_entry = ttk.Entry(root, width=50)
url_entry.pack(pady=10)

generate_btn = ttk.Button(
    root,
    text="Generate QR",
    command=generate_qr
)
generate_btn.pack(pady=20)

image_label = ttk.Label(root)
image_label.pack(pady=20)

download_btn = ttk.Button(
    root,
    text="Download PNG"
)
download_btn.pack(pady=10)

root.mainloop()