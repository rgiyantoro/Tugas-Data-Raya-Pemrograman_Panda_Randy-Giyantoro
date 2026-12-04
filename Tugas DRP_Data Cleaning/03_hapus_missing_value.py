import pandas as pd

# 1. Membaca file hasil dari tahap 2
df = pd.read_csv('02_hasil_standarisasi_teks.csv')

# 2. Menghapus baris yang memiliki data kosong (NaN / null)
df_clean = df.dropna()

# 3. Menyimpan hasil tahap 3 ke file CSV baru tanpa index Python
df_clean.to_csv('03_hasil_hapus_missing.csv', index=False)

print(f"Tahap 3 selesai! Jumlah data: {len(df)} -> {len(df_clean)}")
