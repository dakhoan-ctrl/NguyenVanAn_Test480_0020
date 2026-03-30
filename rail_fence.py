import tkinter as tk
from tkinter import messagebox

def encrypt_rail_fence(text, key):
    rail = [['\n' for i in range(len(text))] for j in range(key)]
    dir_down = False
    row, col = 0, 0
    for i in range(len(text)):
        if (row == 0) or (row == key - 1):
            dir_down = not dir_down
        rail[row][col] = text[i]
        col += 1
        if dir_down:
            row += 1
        else:
            row -= 1
    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])
    return "".join(result)

def decrypt_rail_fence(cipher, key):
    rail = [['\n' for i in range(len(cipher))] for j in range(key)]
    dir_down = None
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False
        rail[row][col] = '*'
        col += 1
        if dir_down:
            row += 1
        else:
            row -= 1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if ((rail[i][j] == '*') and (index < len(cipher))):
                rail[i][j] = cipher[index]
                index += 1
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key-1:
            dir_down = False
        if (rail[row][col] != '*'):
            result.append(rail[row][col])
            col += 1
        if dir_down:
            row += 1
        else:
            row -= 1
    return "".join(result)

def process_encrypt():
    text = entry_text.get()
    try:
        key = int(entry_key.get())
        if key < 2:
            raise ValueError
        res = encrypt_rail_fence(text, key)
        entry_result.delete(0, tk.END)
        entry_result.insert(0, res)
    except ValueError:
        messagebox.showerror("Lỗi", "Key không hợp lệ")

def process_decrypt():
    text = entry_text.get()
    try:
        key = int(entry_key.get())
        if key < 2:
            raise ValueError
        res = decrypt_rail_fence(text, key)
        entry_result.delete(0, tk.END)
        entry_result.insert(0, res)
    except ValueError:
        messagebox.showerror("Lỗi", "Key không hợp lệ")

root = tk.Tk()
root.title("Rail Fence Cipher")

tk.Label(root, text="Văn bản:").grid(row=0, column=0, padx=5, pady=5)
entry_text = tk.Entry(root, width=40)
entry_text.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

tk.Label(root, text="Key (Số dòng):").grid(row=1, column=0, padx=5, pady=5)
entry_key = tk.Entry(root, width=10)
entry_key.grid(row=1, column=1, sticky="w", padx=5, pady=5)

tk.Button(root, text="Mã hoá", command=process_encrypt).grid(row=2, column=1, pady=10)
tk.Button(root, text="Giải mã", command=process_decrypt).grid(row=2, column=2, pady=10)

tk.Label(root, text="Kết quả:").grid(row=3, column=0, padx=5, pady=5)
entry_result = tk.Entry(root, width=40)
entry_result.grid(row=3, column=1, columnspan=2, padx=5, pady=5)

root.mainloop()