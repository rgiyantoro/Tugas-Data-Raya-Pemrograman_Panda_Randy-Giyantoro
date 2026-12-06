import pandas as pd

# 1. Membaca file hasil dari tahap 1
df = pd.read_csv('01_hasil_hapus_duplikat.csv')

# 2. Daftar kolom yang berisi data teks/kategori
kolom_teks = [
    'gender', 
    'internet_access', 
    'part_time_job', 
    'stress_level', 
    'academic_performance'
]

# 3. Menghapus spasi berlebih (.strip()) dan menyamakan format huruf (.title())
for kolom in kolom_teks:
    df[kolom] = df[kolom].astype(str).str.strip().str.title()

# 4. Menyimpan hasil tahap 2 ke file CSV baru tanpa index Python
df.to_csv('02_hasil_standarisasi_teks.csv', index=False)

print("Tahap 2 selesai! Standarisasi teks berhasil disimpan.")
