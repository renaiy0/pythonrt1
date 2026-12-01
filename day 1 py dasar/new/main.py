import pandas as pd # Import library pandas


nama = "Maliq"
umur = 17
tinggi = 170.5
print(nama, umur, tinggi) # Horizntal print
print("Nama:", nama) # Vertikal print
print("Umur:", umur) # Vertikal print
print("Tinggi:", tinggi) # Vertikal print

nilai = [10, 20, 30, 40, 50] # List berisi angka
print(nilai[0])  # Mengambil nilai pertama
print(len(nilai))  # Menghitung panjang list
print(sum(nilai))  # Menjumlahkan semua nilai dalam list
print(max(nilai))  # Menampilkan nilai terbesar dalam list
print(min(nilai))  # Menampilkan nilai terkecil dalam list

# Looping untuk menampilkan semua nilai dalam list
for n in nilai:
    if n >= 30: # (N) variable sementara untuk menampung nilai dari list
        print(n, "LULUS.") 
    else:
        print(n, "TIDAK LULUS.")
      
      
# DATA FRAME  
siswa = {"name": "Maliq", "age": 17, "city": "Jakarta"} # Dictionary berisi data siswa
print(siswa["name"])  # Mengambil nama siswa pertama
print(siswa["age"])   # Mengambil umur siswa pertama
print(siswa["city"])  # Mengambil kota siswa pertama

data = {
    "name": ["Maliq", "Alya", "Rizky", "Dewi", "Budi"],
    "nilai": [100, 90, 80, 70, 60],
    "kelas": ["A", "B", "A", "B", "A"]
}

df = pd.DataFrame(data) # Membuat DataFrame dari dictionary data
print(df) # Menampilkan DataFrame
df.head() # Menampilkan 5 baris pertama DataFrame
df[df["nilai"] > 70] # Mengambil baris dari DataFrame yang memenuhi kondisi
df.groupby("kelas")["nilai"].mean() # Mengelompokkan DataFrame berdasarkan kelas dan menghitung rata-rata nilai
df.sort_values("nilai", ascending=False)  # Mengurutkan DataFrame berdasarkan nilai secara menurun