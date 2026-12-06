import pandas as pd

# 1. Membaca file hasil dari tahap 3
df = pd.read_csv('03_hasil_hapus_missing.csv')

# 2. Menghapus nilai ekstrem (outlier) pada jam belajar per hari (study_hours_per_day == 15.0)
# Menyimpan data yang jam belajarnya wajar (kurang dari 15 jam per hari)
df_final = df[df['study_hours_per_day'] < 15.0]

# 3. Menyimpan hasil akhir ke file CSV baru tanpa index Python
df_final.to_csv('04_hasil_final_bersih.csv', index=False)

print(f"Tahap 4 selesai! Data bersih akhir berjumlah: {len(df_final)} baris.")
