import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Mengatur tema visualisasi
sns.set(style='darkgrid')
st.set_page_config(page_title="Bike Sharing Dashboard", page_icon="🚲", layout="wide")

# -------------------------------------------------------------
# 1. LOAD DATA
# -------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("main_data.csv")
    
    # Ubah kolom tanggal menjadi tipe datetime
    df["dteday"] = pd.to_datetime(df["dteday"])
    
    # Menambahkan kolom label hari kerja/libur
    df['day_type'] = df['workingday'].apply(lambda x: 'Hari Kerja' if x == 1 else 'Akhir Pekan/Libur')
    
    return df

main_df = load_data()

# -------------------------------------------------------------
# 2. SIDEBAR (FITUR FILTER)
# -------------------------------------------------------------
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2972/2972185.png", width=100)
st.sidebar.title("Filter Data 🚲")

# Mengambil tanggal minimum dan maksimum dari dataset
min_date = main_df["dteday"].min()
max_date = main_df["dteday"].max()

# Membuat widget filter tanggal
start_date, end_date = st.sidebar.date_input(
    label='Pilih Rentang Waktu',
    min_value=min_date,
    max_value=max_date,
    value=[min_date, max_date]
)

# Menyaring data berdasarkan input tanggal dari pengguna
filtered_df = main_df[(main_df["dteday"] >= pd.to_datetime(start_date)) & 
                      (main_df["dteday"] <= pd.to_datetime(end_date))]

# Membuat dataframe khusus harian (agar data tidak duplikat untuk perhitungan metrik per hari)
daily_df = filtered_df.drop_duplicates(subset=['dteday']).copy()

# -------------------------------------------------------------
# 3. BAGIAN UTAMA DASHBOARD
# -------------------------------------------------------------
st.title("🚲 Dashboard Analisis Bike Sharing")
st.markdown("Dashboard ini menganalisis tren penyewaan sepeda untuk menjawab kebutuhan konversi pengguna dan manajemen armada.")

# Menampilkan Metric Utama
st.subheader("Ringkasan Data")
col1, col2, col3 = st.columns(3)
with col1:
    # Menggunakan total penjumlahan dari data per jam
    st.metric("Total Penyewaan Sepeda", value=f"{filtered_df['cnt'].sum():,}")
with col2:
    st.metric("Total Pengguna Terdaftar", value=f"{filtered_df['registered'].sum():,}")
with col3:
    st.metric("Total Pengguna Kasual", value=f"{filtered_df['casual'].sum():,}")

st.markdown("---")

# -------------------------------------------------------------
# PERTANYAAN 1: Tren Pengguna Kasual vs Terdaftar
# -------------------------------------------------------------
st.subheader("1. Perbandingan Pengguna pada Hari Kerja vs Akhir Pekan")

# KUNCI PERUBAHANNYA ADA DI SINI: 
# 1. Kita pakai 'daily_df' (data harian)
# 2. Kita pakai '.mean()' (rata-rata), BUKAN '.sum()'
usage_by_daytype = daily_df.groupby('day_type')[['registered_day', 'casual_day']].mean().reset_index()

# Merapikan nama kolom untuk Legend di grafik
usage_by_daytype.rename(columns={'registered_day': 'Terdaftar', 'casual_day': 'Kasual'}, inplace=True)

usage_melted = usage_by_daytype.melt(id_vars='day_type', var_name='Tipe Pengguna', value_name='Rata-rata Penyewaan Harian')

fig1, ax1 = plt.subplots(figsize=(10, 5))
sns.barplot(
    data=usage_melted, 
    x='day_type', 
    y='Rata-rata Penyewaan Harian', 
    hue='Tipe Pengguna',
    palette=['#1f77b4', '#ff7f0e'],
    order=['Hari Kerja', 'Akhir Pekan/Libur'], # Biar urutannya sama kaya notebook-mu
    ax=ax1
)
ax1.set_xlabel("Tipe Hari")
ax1.set_ylabel("Rata-rata Penyewaan per Hari")
ax1.set_title("Rata-rata Harian Pengguna Terdaftar vs Kasual", fontsize=14)
st.pyplot(fig1)

with st.expander("💡 Rekomendasi Program Loyalitas (Jawaban Q1)"):
    # Menggunakan kotak warna biru untuk menyorot Insight
    st.info("**Insight:** Pengguna kasual cenderung lebih aktif pada akhir pekan/hari libur dibandingkan hari kerja.")
    
    st.markdown("**🎯 Rekomendasi Strategi:**")
    st.markdown("""
    1. **Promo "Weekend Explorer to Commuter"** Berikan diskon khusus pendaftaran *membership* yang diiklankan langsung di stasiun sepeda pada hari Sabtu & Minggu.
       
    2. **Referral Reward** Pengguna terdaftar yang berhasil mengajak pengguna kasual mendaftar pada akhir pekan akan mendapatkan gratis sewa 1 hari.
    """)

st.markdown("---")

# -------------------------------------------------------------
# PERTANYAAN 2: Fluktuasi Jam Sibuk & Faktor Cuaca
# -------------------------------------------------------------
st.subheader("2. Fluktuasi Jam Sibuk dan Dampak Suhu")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Grafik Tren Per Jam
    hourly_trend = filtered_df.groupby('hr')['cnt'].mean().reset_index()
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    sns.lineplot(x='hr', y='cnt', data=hourly_trend, marker='o', color='purple', ax=ax2)
    ax2.set_xlabel("Jam (0-23)")
    ax2.set_ylabel("Rata-rata Penyewaan")
    ax2.set_title("Rata-rata Penyewaan Sepeda per Jam")
    ax2.set_xticks(range(0, 24))
    st.pyplot(fig2)

with col_chart2:
    # Grafik Dampak Suhu terhadap Penyewaan Harian (menggunakan dataset harian)
    fig3, ax3 = plt.subplots(figsize=(8, 5))
    sns.scatterplot(
        x='temp_day_avg', 
        y='cnt_day', 
        data=daily_df, 
        hue='weathersit', 
        palette='viridis', 
        alpha=0.8, 
        s=80,
        ax=ax3
    )
    ax3.set_xlabel("Rata-rata Suhu Harian (Normalisasi)")
    ax3.set_ylabel("Total Penyewaan Harian")
    ax3.set_title("Korelasi Suhu & Cuaca terhadap Total Penyewaan Harian")
    st.pyplot(fig3)

with st.expander("⚙️ Rekomendasi Manajemen Armada (Jawaban Q2)"):
    # Menggunakan kotak warna kuning/oranye untuk menyorot Insight operasional
    st.warning("**Insight:** Terdapat dua puncak jam sibuk (08:00 pagi dan 17:00-18:00 sore). Cuaca buruk dan suhu ekstrem menurunkan penyewaan secara drastis.")
    
    st.markdown("**🎯 Rekomendasi Manajemen Armada (24 Jam ke Depan):**")
    st.markdown("""
    1. **Sistem Peringatan Dini Cuaca** Jika ramalan cuaca besok cerah, antisipasi lonjakan di jam 08:00 pagi dan 17:00 sore. Tambahkan stok sepeda di area residensial pada pagi hari, dan area bisnis pada sore hari.
       
    2. **Relokasi Armada Malam Hari** Gunakan armada logistik untuk merelokasi tumpukan sepeda di titik transit bisnis kembali ke stasiun perumahan pada rentang pukul 21:00 - 04:00.
    """)

st.caption("Dibuat dengan ❤️ oleh Calon Data Scientist!")