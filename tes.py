import pandas as pd

file_masuk = 'student_lifestyle_academic_performance_dataset.csv'
file_keluar = 'dataset_bersih_Randy.xlsx'

df = pd.read_csv(file_masuk, on_bad_lines='skip')

df_bersih = df.dropna()
df_bersih = df_bersih.drop_duplicates()

df_bersih = df_bersih[df_bersih['study_hours_per_day'] <= 12.0]
df_bersih = df_bersih[df_bersih['social_media_hours'] <= 12.0]
df_bersih = df_bersih[df_bersih['sleep_hours_per_day'] <= 12.0]

df_bersih.columns = df_bersih.columns.str.strip()

df_bersih.to_excel(file_keluar, index=False)