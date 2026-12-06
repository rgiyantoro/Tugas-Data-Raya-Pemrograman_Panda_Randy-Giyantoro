import pandas as pd

# 1. Membaca file data mentah
df = pd.read_csv('00_data_mentah.csv')

# 2. Menghapus baris data yang duplikat 
df_clean = df.drop_duplicates()

# 3. Menyimpan hasil tahap 1 ke file CSV baru tanpa index Python
df_clean.to_csv('01_hasil_hapus_duplikat.csv', index=False)

print(f"Tahap 1 selesai! Jumlah data: {len(df)} -> {len(df_clean)}")
