# Prediksi Resign Karyawan (Employee Attrition Prediction)

Aplikasi ini merupakan aplikasi web berbasis Streamlit untuk memprediksi kemungkinan karyawan melakukan resign menggunakan pendekatan _Machine Learning_.

Aplikasi ini menyediakan dua model untuk dibandingkan:

1. _Random Forest_
2. _Logistic Regression_

Tujuan utama proyek ini adalah:

* Memprediksi risiko resign karyawan
* Membandingkan perilaku model yang kuat secara prediksi vs stabil dan _interpretable_
* Menyajikan hasil prediksi secara mudah dipahami oleh non-teknis (HR)

---

## Fitur Utama

* Input data karyawan melalui form interaktif
* Pilihan model _Machine Learning_:
  * _Random Forest_
  * _Logistic Regression_

* Output:
  * Status prediksi (Resign / Tetap)
  * Probabilitas risiko resign

---

## Fitur Input

Aplikasi menggunakan fitur-fitur berikut:

* Tingkat kepuasan karyawan
* Evaluasi terakhir
* Jumlah proyek
* Rata-rata jam kerja per bulan
* Lama bekerja di perusahaan
* Riwayat kecelakaan kerja
* Riwayat promosi 5 tahun terakhir
* Departemen
* Tingkat gaji

---

## Teknologi yang Digunakan

* Python
* Streamlit
* scikit-learn
* pandas
* joblib

---

## Cara Menjalankan Secara Lokal

1. Clone repository:

   ```bash
   git clone https://github.com/username/ml_prediksi_karyawan_resign.git
   cd ml_prediksi_karyawan_resign
   ```

2. Install dependency:

   ```bash
   pip install -r requirements.txt
   ```

3. Jalankan aplikasi:

   ```bash
   streamlit run app.py
   ```

---

## Deployment

Aplikasi ini dideploy menggunakan **Streamlit Community Cloud** yang dapat diakses di:
https://mlprediksikaryawanresign.streamlit.app/

---

## Catatan Penting!!!

* Aplikasi ini **bersifat prediktif**, bukan keputusan final.
* Hasil prediksi sebaiknya digunakan sebagai **alat bantu analisis HR**, bukan satu-satunya dasar kebijakan.
* Model Logistic Regression digunakan sebagai pembanding untuk memastikan stabilitas dan kewarasan prediksi.

---

## © 2026. Afriza AHmad Muqoffa
Dikembangkan sebagai proyek pembelajaran dan eksplorasi Machine Learning & Data Science.
