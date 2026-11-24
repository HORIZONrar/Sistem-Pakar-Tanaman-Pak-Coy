# 🌿 HydroCare — Sistem Pakar Diagnosis Penyakit Tanaman Hidroponik

**HydroCare** adalah platform sistem pakar cerdas untuk mendiagnosis penyakit pada tanaman budidaya hidroponik **Pakcoy** (*Brassica rapa subsp. chinensis*) dan **Selada** (*Lactuca sativa*). Sistem ini mengintegrasikan penalaran deduktif **Forward Chaining** berbasis basis pengetahuan (*rule-based reasoning*) dan probabilitas **Bernoulli Naïve Bayes** untuk menangani ketidakpastian gejala di lapangan secara presisi dan transparan.

Aplikasi antarmuka pengguna dikembangkan menggunakan **Streamlit** dengan estetika **Dark Mode & Sustainable Hydroponic Tech ("Sistem-Able")** yang modern, responsif, dan kaya fitur agrikultur.

---

## 🌟 Fitur Utama Aplikasi Web

1. **🏠 Beranda (Landing Page & Ikhtisar Sistem)**
   - Sambutan resmi dan profil sistem pakar HydroCare.
   - 4 Kartu metrik ringkas: akurasi model (Pakcoy 94.44%, Selada 83.33%), 8 aturan aktif, dan Laplace smoothing Naïve Bayes.
   - Alur kerja sistem 4 tahap sederhana serta perbandingan keunggulan metode hibrida.
   - Tombol navigasi cepat (*Call-to-Action*) menuju modul diagnosis dan monitoring nutrisi.

2. **🔬 Diagnosis Penyakit (Core Engine)**
   - Pemilihan komoditas tanaman (**Pakcoy** & **Selada**).
   - **Filter Gejala Berdasarkan Organ Tanaman** (Semua Bagian, Daun, Batang & Pangkal, Akar, dll.).
   - **Sampel Skenario Pengujian Klinis** untuk simulasi pengujian cepat.
   - Evaluasi keselarasan metode: Indikator status apakah hasil Forward Chaining dan Naïve Bayes **Konsisten**, **Estimasi Naïve Bayes**, atau **Berbeda**.
   - **Visualisasi Probabilitas Interaktif** menggunakan Plotly Horizontal Bar Chart bertema gelap.
   - **Pohon Penelusuran Aturan Forward Chaining** menampilkan premis yang terpenuhi dan belum terpenuhi secara transparan (*explainable AI*).
   - **SOP Penanganan Agroteknologi Lengkap**: Tindakan darurat segera, penyesuaian pH/PPM/suhu air nutrisi, dan biokontrol hayati.
   - **Ekspor Laporan Diagnosis**: Unduh laporan lengkap dalam format `.txt` atau data probabilitas `.csv`.

3. **📊 Metodologi & Basis Aturan**
   - Penjelasan matematis dan konseptual metode **Forward Chaining** ($Premis \subseteq Gejala$) dan **Bernoulli Naïve Bayes** dengan Laplace Smoothing ($\alpha = 1.0$).
   - Evaluasi akurasi model pada data sintetis kepustakaan (Pakcoy: **94.44%**, Selada: **83.33%**).
   - Matriks penelusuran seluruh 8 aturan aktif basis pengetahuan.

4. **📚 Katalog Penyakit & Gejala**
   - Katalog lengkap 10 penyakit dengan nama latin, klasifikasi patogen, deskripsi klinis, faktor pemicu lingkungan, dan rujukan ilmiah.
   - Katalog 27 gejala patologis terorganisir per bagian organ tanaman.
   - Matriks 29 relasi keterkaitan antara gejala dan penyakit.

5. **💧 Parameter Kualitas Larutan Nutrisi ("Sistem-Able")**
   - **Kalkulator Kualitas Air Tandon**: Evaluasi interaktif parameter pH (4.0–9.0), konsentrasi PPM/EC, dan suhu air (°C) beserta rekomendasi koreksi langsung (*pH UP*, *pH DOWN*, pengenceran nutrisi, aerasi DO, pendinginan tandon).
   - Tabel standar komparatif parameter ideal Pakcoy vs Selada.
   - Prosedur Standar Operasional (SOP) sanitasi tandon dan protokol disinfeksi $H_2O_2$ Food Grade untuk mencegah *Pythium* dan bakteri busuk.

6. **📜 Riwayat Pemeriksaan (Audit Trail)**
   - Log otomatis seluruh diagnosis yang dilakukan selama sesi aplikasi berjalan.
   - Fitur ekspor histori riwayat ke format `.csv` atau `.json`.

---

## 📂 Struktur Direktori Proyek

```text
HydroCare_Backend/
│
├── .streamlit/
│   └── config.toml                  # Konfigurasi Dark Mode Streamlit
│
├── backend/
│   └── diagnosis.py                 # Core inferensi FC & Naïve Bayes
│
├── data/
│   ├── data_penyakit.csv            # 10 data penyakit & sumber pustaka
│   ├── data_gejala.csv              # 27 data gejala patologis
│   ├── data_aturan.csv              # 8 aturan Forward Chaining
│   └── data_relasi.csv              # 29 relasi gejala-penyakit
│
├── models/
│   ├── model_naive_bayes_pakcoy.pkl # Model Bernoulli NB Pakcoy (3 kelas)
│   └── model_naive_bayes_selada.pkl # Model Bernoulli NB Selada (7 kelas)
│
├── utils/
│   ├── __init__.py
│   └── knowledge_data.py            # Ensiklopedia patologi, preset, & SOP nutrisi
│
├── app.py                           # Aplikasi Web Streamlit Utama
├── test_system.py                   # Skrip pengujian otomatis (unit tests)
└── README.md                        # Dokumentasi sistem
```

---

## 🚀 Persyaratan & Cara Menjalankan

### 1. Prasyarat Lingkungan
Pastikan Python versi 3.9+ sudah terpasang. Library yang diperlukan:
- `streamlit`
- `pandas`
- `scikit-learn`
- `joblib`
- `plotly`

Untuk menginstal seluruh ketergantungan:
```bash
pip install streamlit pandas scikit-learn joblib plotly
```

### 2. Menjalankan Aplikasi Web
Buka terminal / PowerShell di direktori utama `HydroCare_Backend`, lalu jalankan:

```bash
streamlit run app.py
```

Aplikasi web HydroCare akan secara otomatis terbuka di peramban (browser) default Anda pada alamat:
`http://localhost:8501`

---

## 🧪 Menjalankan Pengujian Otomatis

Untuk memverifikasi integritas basis data, keterkaitan relasi, dan akurasi model inferensi:

```bash
python test_system.py
```

---

## 📖 Referensi Ilmiah

1. **Tarigan et al. (2022)** — Basis pengetahuan dan relasi patologi tanaman Pakcoy (*Brassica rapa subsp. chinensis*).
2. **Minfo Polgan (2024)** — Basis pengetahuan sistem pakar identifikasi penyakit tanaman Selada (*Lactuca sativa*).
