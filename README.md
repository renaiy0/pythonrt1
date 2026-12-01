# 🐍 Catatan Belajar Python: Dasar Pengolahan Data

Dokumentasi belajar Python dari nol dengan fokus pada **pengolahan data menggunakan pandas**. Repositori ini adalah catatan pribadi: setiap file berisi kode beserta komentar berbahasa Indonesia untuk menjelaskan cara kerjanya.

> 🚧 Dokumentasi ini terus diperbarui seiring perkembangan belajar saya.

---

## 📁 Isi Repositori

```
belajar-python/
├── main.py     # Catatan materi dasar Python + pandas (lengkap dengan komentar)
├── t1.py       # Latihan 1: list, sum, sorted, dan DataFrame sederhana
└── README.md   # Dokumentasi ini
```

---

## 📚 Ringkasan Materi

### `main.py` — Materi Dasar

| Topik | Yang dipelajari |
|---|---|
| **Variabel & tipe data** | String, integer, float, dan menampilkannya dengan `print()` |
| **List** | Mengambil elemen (`nilai[0]`), `len()`, `sum()`, `max()`, `min()` |
| **Perulangan & kondisi** | `for`, `if`, `else` untuk menentukan status LULUS / TIDAK LULUS |
| **Dictionary** | Menyimpan data berpasangan key–value dan mengambil nilainya |
| **DataFrame pandas** | Membuat DataFrame dari dictionary, `head()`, filter baris, `groupby()`, `sort_values()` |

### `t1.py` — Latihan 1

- Mengolah list nilai dengan indeks, `sum()`, dan `sorted()`
- Membuat DataFrame dari data diri
- Memfilter data (`umur > 20`) dan mengurutkan secara menurun

---

## 💡 Contoh Potongan Kode

**Perulangan dan kondisi pada list**
```python
nilai = [10, 20, 30, 40, 50]

for n in nilai:
    if n >= 30:
        print(n, "LULUS.")
    else:
        print(n, "TIDAK LULUS.")
```

**Membuat dan mengolah DataFrame**
```python
import pandas as pd

data = {
    "name": ["Maliq", "Alya", "Rizky", "Dewi", "Budi"],
    "nilai": [100, 90, 80, 70, 60],
    "kelas": ["A", "B", "A", "B", "A"]
}

df = pd.DataFrame(data)

print(df[df["nilai"] > 70])                      # filter baris
print(df.groupby("kelas")["nilai"].mean())       # rata-rata nilai per kelas
print(df.sort_values("nilai", ascending=False))  # urutkan dari nilai terbesar
```

---

## 🛠️ Teknologi

- Python 3
- [pandas](https://pandas.pydata.org/)
- VS Code

---

## 🗺️ Rencana Belajar Selanjutnya

- [ ] Membaca dan mengolah file CSV
- [ ] Membersihkan data (missing value dan duplikat)
- [ ] Visualisasi data dengan matplotlib
- [ ] Membuat proyek analisis data pertama (di repositori terpisah)

---

## 👤 Penulis

**Maliq** — sedang belajar Python untuk pengolahan data.
