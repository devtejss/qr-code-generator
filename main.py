import tkinter as tk
from tkinter import ttk

# Create Window 
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("500x600")
root.resizable(False,False)

# Title
title = ttk.Label(
    root,
    text = "QR Code Generator",
    font = ("Arial",20,"bold")
)
title.pack(pady=20)

# URL Label
label = ttk.Label(root,text="Enter URL:")
label.pack()

# URL Entry
url_entry = ttk.Entry(root, width=50)
url_entry.pack(pady=10)

# Generate Button
generate_btn = ttk.Button(root, text="Generate QR")
generate_btn.pack(pady=20)

# Placeholder For QR Image
image_label = ttk.Label(root)
image_label.pack(pady=20)

# Download Button
download_btn = ttk.Button(root , text="Download PNG")
download_btn.pack(pady=10)

root.mainloop()