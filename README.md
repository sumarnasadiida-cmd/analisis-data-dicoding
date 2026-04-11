# 🚲 Dashboard Analisis Data: Bike Sharing Dataset

Dashboard interaktif ini dibangun menggunakan **Streamlit** untuk menganalisis tren penyewaan sepeda berdasarkan faktor waktu, hari kerja vs libur, serta pengaruh kondisi cuaca.

## 📌 Pertanyaan Bisnis
1. Bagaimana perbedaan tren jumlah penyewaan sepeda antara pengguna terdaftar (*registered*) dan pengguna kasual (*casual*) pada hari kerja dibandingkan dengan akhir pekan/hari libur?
2. Seberapa signifikan dampak perubahan suhu (*temp*) dan kondisi cuaca (*weathersit*) terhadap lonjakan total penyewaan sepeda?

## 📁 Struktur Direktori
Berikut adalah susunan folder dan file dalam proyek ini:

```text
Submission/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   ├── day.csv
│   └── hour.csv
├── notebook.ipynb
├── README.md
└── requirements.txt
```

## 🛠️ Setup Environment
1. Membuat virtual environment bernama "env"
  ```bash
  python -m venv env
  ```
2.. Mengaktifkan environment (Untuk pengguna Windows)
  ```bash
.\env\Scripts\activate
  ```
3. Menginstal semua library yang dibutuhkan
  ```bash
pip install -r requirements.txt
```

## 🚀 Cara Menjalankan Dashboard
1. Masuk ke folder dashboard:
   ```bash
   cd dashboard
2. Menjalankan aplikasi web Streamlit
   ```bash
   streamlit run dashboard.py

