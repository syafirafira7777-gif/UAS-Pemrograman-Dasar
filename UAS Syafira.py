import tkinter as tk
from tkinter import messagebox

# Data disimpan pakai Dictionary di dalam List (Syarat UAS No.2)
daftar_pengeluaran = []

# Fungsi 1: Tambah (Syarat No.3)
def tambah_pengeluaran():
    nama = entry_nama.get()
    jumlah = entry_jumlah.get()
    
    if nama == "" or jumlah == "":
        messagebox.showwarning("Peringatan", "Nama dan jumlah harus diisi!")
        return
    
    # Error Handling (Syarat No.5)
    try:
        jumlah_int = int(jumlah)
        data = {"nama": nama, "jumlah": jumlah_int}
        daftar_pengeluaran.append(data)
        update_tampilan()
        entry_nama.delete(0, tk.END)
        entry_jumlah.delete(0, tk.END)
        label_total.config(text=f"Total: Rp {hitung_total()}")
    except ValueError:
        messagebox.showerror("Error", "Jumlah harus angka! Contoh: 15000")

# Fungsi 2: Tampilkan (pakai perulangan - Syarat No.4)
def update_tampilan():
    listbox.delete(0, tk.END)
    for i, item in enumerate(daftar_pengeluaran, 1):
        listbox.insert(tk.END, f"{i}. {item['nama']} - Rp {item['jumlah']}")

# Fungsi 3: Hitung Total
def hitung_total():
    total = 0
    for item in daftar_pengeluaran: # Perulangan for
        total += item["jumlah"]
    return total

# Fungsi 4: Hapus
def hapus_pengeluaran():
    try:
        index = listbox.curselection()[0]
        del daftar_pengeluaran[index]
        update_tampilan()
        label_total.config(text=f"Total: Rp {hitung_total()}")
    except IndexError:
        messagebox.showwarning("Peringatan", "Pilih data yang mau dihapus dulu!")

# --- SETUP GUI ---
root = tk.Tk()
root.title("UAS Keuangan Pribadi - Syafira TI 1C")
root.geometry("400x500")
root.config(bg="#f0f0f0")

tk.Label(root, text="APLIKASI KEUANGAN PRIBADI", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=15)

frame_input = tk.Frame(root, bg="#f0f0f0")
frame_input.pack(pady=5)

tk.Label(frame_input, text="Nama Pengeluaran:", bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_nama = tk.Entry(frame_input, width=25)
entry_nama.grid(row=0, column=1, pady=5)

tk.Label(frame_input, text="Jumlah (Rp):", bg="#f0f0f0").grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_jumlah = tk.Entry(frame_input, width=25)
entry_jumlah.grid(row=1, column=1, pady=5)

tk.Button(root, text="Tambah Pengeluaran", command=tambah_pengeluaran, bg="#4CAF50", fg="white", width=30).pack(pady=10)

listbox = tk.Listbox(root, width=50, height=12)
listbox.pack(pady=10)

frame_aksi = tk.Frame(root, bg="#f0f0f0")
frame_aksi.pack()

tk.Button(frame_aksi, text="Hapus Terpilih", command=hapus_pengeluaran, bg="#f44336", fg="white", width=15).grid(row=0, column=0, padx=5)
tk.Button(frame_aksi, text="Reset", command=lambda: [daftar_pengeluaran.clear(), update_tampilan(), label_total.config(text="Total: Rp 0")], bg="gray", fg="white", width=15).grid(row=0, column=1, padx=5)

label_total = tk.Label(root, text="Total: Rp 0", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#2196F3")
label_total.pack(pady=20)

root.mainloop()