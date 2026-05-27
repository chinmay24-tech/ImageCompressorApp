# ---------- Fix Python Path (IMPORTANT) ----------
import sys
import os

# Add project root directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# ---------- Imports ----------
import tkinter as tk
from tkinter import filedialog, messagebox

from backend.image_compressor import compress_image


# ---------- Main Window ----------
root = tk.Tk()
root.title("Image Compressor")
root.geometry("400x320")
root.resizable(False, False)

selected_file = None


# ---------- Functions ----------
def select_image():
    global selected_file
    selected_file = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if selected_file:
        file_label.config(text=os.path.basename(selected_file))


def compress_image_ui():
    if not selected_file:
        messagebox.showerror("Error", "Please select an image first")
        return

    quality = quality_slider.get()

    output_path = filedialog.asksaveasfilename(
        title="Save Compressed Image",
        defaultextension=".jpg",
        filetypes=[("JPEG Image", "*.jpg")]
    )

    if not output_path:
        return

    original, compressed = compress_image(
        selected_file,
        output_path,
        quality
    )

    result_label.config(
        text=f"Original: {original // 1024} KB\nCompressed: {compressed // 1024} KB"
    )

    messagebox.showinfo("Success", "Image compressed successfully!")


# ---------- UI Elements ----------
title_label = tk.Label(root, text="Image Compressor", font=("Arial", 16))
title_label.pack(pady=10)

select_button = tk.Button(root, text="Select Image", width=20, command=select_image)
select_button.pack(pady=5)

file_label = tk.Label(root, text="No file selected")
file_label.pack(pady=5)

quality_label = tk.Label(root, text="Compression Quality")
quality_label.pack(pady=5)

quality_slider = tk.Scale(root, from_=10, to=90, orient="horizontal")
quality_slider.set(60)
quality_slider.pack(pady=5)

compress_button = tk.Button(
    root,
    text="Compress Image",
    width=20,
    command=compress_image_ui
)
compress_button.pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack(pady=5)

# ---------- Start App ----------
root.mainloop()
