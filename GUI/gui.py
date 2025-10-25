import tkinter as tk
from tkinter import ttk
from math import pi
import matplotlib.pyplot as plt
import numpy as np

def hitung():
    try:
        r = float(entry_r.get())
        mode = combo_mode.get()

        if mode == "Luas":
            hasil = pi * r**2
            label_hasil.config(text=f"Luas = {hasil:.2f}")
        else:
            hasil = 2 * pi * r
            label_hasil.config(text=f"Keliling = {hasil:.2f}")

        # plot lingkaran
        theta = np.linspace(0, 2*pi, 100)
        x = r * np.cos(theta)
        y = r * np.sin(theta)

        plt.figure(figsize=(4,4))
        plt.plot(x, y)
        plt.title(f"Lingkaran dengan jari-jari {r}")
        plt.axis("equal")
        plt.show()
    except ValueError:
        label_hasil.config(text="Masukkan angka yang valid!")

# === GUI ===
root = tk.Tk()
root.title("Perhitungan Lingkaran")
root.geometry("300x250")

tk.Label(root, text="Masukkan jari-jari:").pack(pady=5)
entry_r = tk.Entry(root)
entry_r.pack()

tk.Label(root, text="Pilih mode perhitungan:").pack(pady=5)
combo_mode = ttk.Combobox(root, values=["Luas", "Keliling"])
combo_mode.current(0)
combo_mode.pack()

tk.Button(root, text="Hitung dan Plot", command=hitung).pack(pady=10)

label_hasil = tk.Label(root, text="", font=("Arial", 12))
label_hasil.pack(pady=10)

root.mainloop()
