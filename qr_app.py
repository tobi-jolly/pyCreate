import qrcode
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

def generate_qr():
    data = entry.get()
    if data.strip() == "":
        status.config(text="⚠ Please enter some text or link", fg="red")
        return
    
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # Show QR in the app
    qr_img = img.resize((200, 200))
    tk_img = ImageTk.PhotoImage(qr_img)
    qr_label.config(image=tk_img)
    qr_label.image = tk_img

    # Store image for saving later
    generate_qr.qr_image = img
    status.config(text="✅ QR generated, click 'Save As' to save", fg="green")


def save_qr():
    if not hasattr(generate_qr, "qr_image"):
        status.config(text="⚠ Generate a QR code first", fg="red")
        return
    
    # Open Save As dialog
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")]
    )
    if file_path:
        generate_qr.qr_image.save(file_path)
        status.config(text=f"💾 QR saved as {file_path}", fg="blue")


# Setup GUI
root = Tk()
root.title("QR Code Generator")
root.geometry("500x600")

Label(root, text="Enter text or link:", font=("Arial", 12)).pack(pady=10)
entry = Entry(root, width=40)
entry.pack(pady=5)

Button(root, text="Generate QR", command=generate_qr).pack(pady=10)
Button(root, text="Save As", command=save_qr).pack(pady=5)

qr_label = Label(root)
qr_label.pack(pady=10)

status = Label(root, text="", font=("Arial", 10))
status.pack()

root.mainloop()
