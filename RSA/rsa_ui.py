import tkinter as tk
from tkinter import messagebox
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

# Khởi tạo khóa RSA (2048 bit)
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

def process_encrypt():
    text = entry_text.get()
    if not text:
        messagebox.showwarning("Lỗi", "Vui lòng nhập văn bản")
        return
    try:
        ciphertext = public_key.encrypt(
            text.encode('utf-8'),
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        entry_result.delete(0, tk.END)
        entry_result.insert(0, ciphertext.hex())
    except Exception as e:
        messagebox.showerror("Lỗi", str(e))

def process_decrypt():
    hex_cipher = entry_text.get()
    if not hex_cipher:
        messagebox.showwarning("Lỗi", "Vui lòng nhập mã Hex cần giải mã")
        return
    try:
        ciphertext = bytes.fromhex(hex_cipher)
        plaintext = private_key.decrypt(
            ciphertext,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )
        entry_result.delete(0, tk.END)
        entry_result.insert(0, plaintext.decode('utf-8'))
    except Exception:
        messagebox.showerror("Lỗi", "Giải mã thất bại (Sai định dạng hoặc sai khóa)")

root = tk.Tk()
root.title("RSA Encryption Tool")

tk.Label(root, text="Văn bản / Mã Hex:").grid(row=0, column=0, padx=5, pady=5)
entry_text = tk.Entry(root, width=50)
entry_text.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

tk.Button(root, text="Mã hoá (Public Key)", command=process_encrypt).grid(row=1, column=1, pady=10)
tk.Button(root, text="Giải mã (Private Key)", command=process_decrypt).grid(row=1, column=2, pady=10)

tk.Label(root, text="Kết quả:").grid(row=2, column=0, padx=5, pady=5)
entry_result = tk.Entry(root, width=50)
entry_result.grid(row=2, column=1, columnspan=2, padx=5, pady=5)

root.mainloop()