import os
import shutil
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import qrcode

# ---------------- Settings ---------------- #

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

os.makedirs("generated", exist_ok=True)

current_file = None

# ---------------- Functions ---------------- #

def generate_qr():
    global current_file

    url = url_entry.get().strip()

    if not url:
        messagebox.showerror("Error", "Please enter a URL.")
        return

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    current_file = "generated/temp_qr.png"
    img.save(current_file)

    preview = ctk.CTkImage(
        light_image=Image.open(current_file),
        dark_image=Image.open(current_file),
        size=(280, 280)
    )

    image_label.configure(image=preview, text="")
    image_label.image = preview


def download_qr():
    global current_file

    if current_file is None:
        messagebox.showerror("Error", "Generate a QR Code first.")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")],
        initialfile="qr_code.png"
    )

    if filename:
        shutil.copy(current_file, filename)
        messagebox.showinfo(
            "Success",
            "QR Code downloaded successfully!"
        )


# ---------------- Window ---------------- #

app = ctk.CTk()
app.title("QR Code Generator")
app.geometry("700x760")
app.resizable(False, False)

# ---------------- Title ---------------- #

title = ctk.CTkLabel(
    app,
    text="QR Code Generator",
    font=("Segoe UI", 34, "bold")
)
title.pack(pady=(25, 5))

subtitle = ctk.CTkLabel(
    app,
    text="Generate beautiful QR Codes instantly",
    font=("Segoe UI", 16)
)
subtitle.pack(pady=(0, 25))

# ---------------- URL Input ---------------- #

url_entry = ctk.CTkEntry(
    app,
    width=600,
    height=55,
    placeholder_text="Paste your URL here...",
    font=("Segoe UI", 18),
    corner_radius=12
)
url_entry.pack()

# ---------------- Generate Button ---------------- #

generate_btn = ctk.CTkButton(
    app,
    text="Generate QR Code",
    width=220,
    height=50,
    font=("Segoe UI", 17, "bold"),
    command=generate_qr
)
generate_btn.pack(pady=25)

# ---------------- QR Preview ---------------- #

image_label = ctk.CTkLabel(
    app,
    text="Your QR Code will appear here",
    width=300,
    height=300
)
image_label.pack(pady=20)

# ---------------- Download Button ---------------- #

download_btn = ctk.CTkButton(
    app,
    text="Download PNG",
    width=220,
    height=50,
    font=("Segoe UI", 17, "bold"),
    fg_color="#16a34a",
    hover_color="#15803d",
    command=download_qr
)
download_btn.pack(pady=20)

# ---------------- Footer ---------------- #

footer = ctk.CTkLabel(
    app,
    text="Made with ❤️ using Python",
    font=("Segoe UI", 12)
)
footer.pack(side="bottom", pady=20)

app.mainloop()