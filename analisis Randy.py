import os
import pandas as pd

FILE_DATA = "04_hasil_final_bersih.csv"       
FOLDER_OUTPUT = "hasil_analisis_Randy"    

os.makedirs(FOLDER_OUTPUT, exist_ok=True)

# 1. PERSIAPAN DATA
df = pd.read_csv(FILE_DATA)


# 2. PEMETAAN KOLOM
# Tujuan Dashboard: Menganalisis faktor kebiasaan seperti jam belajar, medsos, stres, kerja 
# terhadap performa akademik (exam_score & cgpa) mahasiswa.
kolom_identitas = "student_id"
kolom_urutan = "age"  # Pengganti kolom waktu untuk melihat tren berdasarkan usia

kolom_angka_utama = "exam_score"
kolom_angka_lain = [
    "cgpa",
    "study_hours_per_day",
    "sleep_hours_per_day",
    "social_media_hours",
    "attendance_percentage"
]

kolom_kategori_utama = "academic_performance"
kolom_kategori_kedua = "stress_level"

# 3. KOLOM TURUNAN
# Membuat kelompok usia dari kolom 'age' & kategori durasi belajar
df["Kelompok_Usia"] = pd.cut(
    df["age"],
    bins=[16, 19, 22, 26],
    labels=["Remaja Akhir (17-19)", "Dewasa Muda (20-22)", "Mahasiswa Akhir (23-25)"]
)

df["Kategori_Jam_Belajar"] = pd.cut(
    df["study_hours_per_day"],
    bins=[0, 2.5, 5.0, 10.0],
    labels=["Rendah (<=2.5 jam)", "Sedang (2.5-5 jam)", "Tinggi (>5 jam)"]
)

# 4. PERHITUNGAN KPI (5 KPI UTAMA)
jumlah_mahasiswa = df[kolom_identitas].nunique()
rata_nilai_ujian = round(df["exam_score"].mean(), 2)
rata_cgpa = round(df["cgpa"].mean(), 2)
rata_jam_belajar = round(df["study_hours_per_day"].mean(), 2)
rata_kehadiran = round(df["attendance_percentage"].mean(), 2)

df_kpi = pd.DataFrame({
    "Metrik_KPI": [
        "Total Mahasiswa",
        "Rata-rata Nilai Ujian (Exam Score)",
        "Rata-rata IPK (CGPA)",
        "Rata-rata Jam Belajar per Hari",
        "Rata-rata Persentase Kehadiran (%)"
    ],
    "Nilai": [
        jumlah_mahasiswa,
        rata_nilai_ujian,
        rata_cgpa,
        rata_jam_belajar,
        rata_kehadiran
    ]
})
df_kpi.to_csv(f"{FOLDER_OUTPUT}/1_ringkasan_kpi.csv", index=False)

# 5. PENGELOMPOKAN
# A. pengelompokan berdasarkan Performa Akademik (Good, Average, Poor)
df_group_performa = (
    df.groupby(kolom_kategori_utama)
    .agg(
        Jumlah_Mahasiswa=("student_id", "count"),
        Total_Skor_Ujian=("exam_score", "sum"),
        Rata_Nilai_Ujian=("exam_score", "mean"),
        Rata_CGPA=("cgpa", "mean"),
        Rata_Jam_Belajar=("study_hours_per_day", "mean"),
        Rata_Jam_Medsos=("social_media_hours", "mean")
    )
    .round(2)
    .sort_values(by="Rata_Nilai_Ujian", ascending=False)
    .reset_index()
)
df_group_performa["Porsi_Mahasiswa_%"] = (
    df_group_performa["Jumlah_Mahasiswa"] / jumlah_mahasiswa * 100
).round(2)
df_group_performa.to_csv(f"{FOLDER_OUTPUT}/2_grouping_performa_akademik.csv", index=False)

# B. pengelompokan berdasarkan Tingkat Stres (Low, Medium, High)
df_group_stres = (
    df.groupby(kolom_kategori_kedua)
    .agg(
        Jumlah_Mahasiswa=("student_id", "count"),
        Rata_Nilai_Ujian=("exam_score", "mean"),
        Rata_CGPA=("cgpa", "mean"),
        Rata_Jam_Tidur=("sleep_hours_per_day", "mean")
    )
    .round(2)
    .sort_values(by="Rata_Nilai_Ujian", ascending=False)
    .reset_index()
)
df_group_stres.to_csv(f"{FOLDER_OUTPUT}/3_grouping_tingkat_stres.csv", index=False)


# 6. ANALISIS TREN BERDASARKAN USIA & TABEL SILANG
# A. Tren Performa per Usia & Pertumbuhannya
df_tren_usia = (
    df.groupby(kolom_urutan)
    .agg(
        Jumlah_Mahasiswa=("student_id", "count"),
        Rata_Nilai_Ujian=("exam_score", "mean"),
        Rata_CGPA=("cgpa", "mean")
    )
    .round(2)
    .reset_index()
)
df_tren_usia["Perubahan_Skor_Dari_Usia_Sebelumnya_%"] = (
    df_tren_usia["Rata_Nilai_Ujian"].pct_change() * 100
).round(2)
df_tren_usia.to_csv(f"{FOLDER_OUTPUT}/4_tren_per_usia.csv", index=False)

# B. Tren berdasarkan Kolom Turunan 
df_kelompok_usia = (
    df.groupby("Kelompok_Usia", observed=False)
    .agg(
        Jumlah_Mahasiswa=("student_id", "count"),
        Rata_Nilai_Ujian=("exam_score", "mean"),
        Rata_CGPA=("cgpa", "mean")
    )
    .round(2)
    .reset_index()
)
df_kelompok_usia.to_csv(f"{FOLDER_OUTPUT}/5_tren_kelompok_usia.csv", index=False)

# C. Pivot Table : Performa Akademik vs Status Kerja Paruh Waktu
df_pivot = pd.pivot_table(
    df,
    values="exam_score",
    index="academic_performance",
    columns="part_time_job",
    aggfunc="mean"
).round(2).reset_index()
df_pivot.columns.name = None
df_pivot = df_pivot.rename(columns={"No": "Rata_Skor_Tidak_Kerja", "Yes": "Rata_Skor_Part_Time"})
df_pivot.to_csv(f"{FOLDER_OUTPUT}/6_pivot_performa_vs_kerja.csv", index=False)

# D. Peringkat 10 Mahasiswa dengan Nilai Ujian & CGPA Tertinggi
df_top10 = (
    df[["student_id", "age", "gender", "study_hours_per_day", "exam_score", "cgpa", "academic_performance"]]
    .sort_values(by=["exam_score", "cgpa"], ascending=False)
    .head(10)
)
df_top10.to_csv(f"{FOLDER_OUTPUT}/7_top10_mahasiswa.csv", index=False)


# OUTPUT 
usia_tertinggi = df_tren_usia.loc[df_tren_usia["Rata_Nilai_Ujian"].idxmax()]
porsi_terbesar = df_group_performa.sort_values(by="Jumlah_Mahasiswa", ascending=False).iloc[0]

print(" Analisis telah selesai", FOLDER_OUTPUT)
print(f"- Usia dengan rata-rata nilai tertinggi : Usia {int(usia_tertinggi['age'])} tahun (Skor: {usia_tertinggi['Rata_Nilai_Ujian']})")
print(f"- Kelompok performa porsi terbesar     : {porsi_terbesar['academic_performance']} ({porsi_terbesar['Porsi_Mahasiswa_%']}%)")
