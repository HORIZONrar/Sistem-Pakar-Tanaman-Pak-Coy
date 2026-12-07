"""
HydroCare — Sistem Pakar Diagnosis Penyakit Tanaman Hidroponik
Implementasi Metode Forward Chaining dan Bernoulli Naïve Bayes.
Arsitektur: Dark Theme Profesional & Agroteknologi Berkelanjutan.
"""

import base64
from datetime import datetime
import json
from pathlib import Path
import warnings
import pandas as pd
import plotly.express as px
import streamlit as st

# Mencegah peringatan deprecation scikit-learn & streamlit di terminal
warnings.filterwarnings("ignore")

# Konfigurasi Path dan Aset Logo
BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "logo_clean.png"
FAVICON_PATH = BASE_DIR / "assets" / "favicon.png"

def get_logo_base64():
    if LOGO_PATH.exists():
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""

LOGO_B64 = get_logo_base64()

# Import fungsi backend
from backend.diagnosis import (
    diagnosis_hydrocare,
    get_gejala,
    get_penyakit,
    data_aturan,
    data_gejala,
    data_penyakit,
    data_relasi,
)

# Import data ensiklopedia, panduan nutrisi, dan metadata gejala
from utils.knowledge_data import (
    DETAIL_PENYAKIT,
    METADATA_GEJALA,
    PARAMETER_HIDROPONIK,
    PRESET_DIAGNOSIS,
)

# ==============================================================================
# 1. KONFIGURASI HALAMAN SISTEM
# ==============================================================================

st.set_page_config(
    page_title="HydroCare — Sistem Pakar Hidroponik",
    page_icon=str(FAVICON_PATH) if FAVICON_PATH.exists() else "🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# 2. GAYA VISUAL (DARK THEME PROFESIONAL & RESPONSIVE)
# ==============================================================================

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 1360px;
    }

    /* Banner Header */
    .portal-banner {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(30, 41, 59, 0.75) 100%);
        border: 1px solid rgba(51, 65, 85, 0.6);
        border-left: 4px solid #10B981;
        border-radius: 10px;
        padding: 18px 24px;
        margin-bottom: 20px;
    }
    .portal-title {
        color: #F8FAFC;
        font-size: 1.6rem;
        font-weight: 700;
        margin: 0 0 5px 0;
        letter-spacing: -0.3px;
    }
    .portal-desc {
        color: #94A3B8;
        font-size: 0.9rem;
        line-height: 1.5;
        margin: 0;
    }

    /* Hero Beranda */
    .hero-home {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.12) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid rgba(51, 65, 85, 0.6);
        border-radius: 12px;
        padding: 28px 32px;
        margin-bottom: 22px;
    }

    /* Kartu Informasi & Wadah */
    .info-card {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(51, 65, 85, 0.5);
        border-radius: 8px;
        padding: 16px 20px;
        margin-bottom: 14px;
    }

    /* Status Badge */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.2px;
    }
    .badge-success {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.4);
    }
    .badge-warning {
        background: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.4);
    }
    .badge-danger {
        background: rgba(244, 63, 94, 0.15);
        color: #FB7185;
        border: 1px solid rgba(244, 63, 94, 0.4);
    }
    .badge-info {
        background: rgba(6, 182, 212, 0.15);
        color: #38BDF8;
        border: 1px solid rgba(6, 182, 212, 0.4);
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0B1120;
        border-right: 1px solid rgba(51, 65, 85, 0.4);
    }
    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background-color: rgba(15, 23, 42, 0.6);
        padding: 4px;
        border-radius: 8px;
        border: 1px solid rgba(51, 65, 85, 0.5);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 6px;
        padding: 7px 14px;
        font-weight: 600;
        color: #94A3B8;
        font-size: 0.85rem;
    }
    .stTabs [aria-selected="true"] {
        background-color: #10B981 !important;
        color: #FFFFFF !important;
    }

    /* Code & Typography */
    code, pre {
        font-family: 'JetBrains Mono', monospace !important;
        background-color: #0F172A !important;
        color: #38BDF8 !important;
    }
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Helper untuk render banner
def render_banner(title, description):
    return f"""
    <div class="portal-banner">
        <h1 class="portal-title">{title}</h1>
        <p class="portal-desc">{description}</p>
    </div>
    """

# ==============================================================================
# 3. MANAJEMEN STATE SISTEM
# ==============================================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "selected_symptoms" not in st.session_state:
    st.session_state.selected_symptoms = []

if "active_plant" not in st.session_state:
    st.session_state.active_plant = "Pakcoy"

if "last_diagnosis" not in st.session_state:
    st.session_state.last_diagnosis = None

MENU_OPTIONS = [
    "Beranda",
    "Diagnosis Penyakit",
    "Metodologi & Basis Aturan",
    "Katalog Penyakit & Gejala",
    "Parameter Kualitas Larutan Nutrisi",
    "Riwayat Pemeriksaan",
]

def set_nav_page(page_name: str):
    """Callback navigasi antar-halaman yang aman untuk widget lifecycle Streamlit."""
    st.session_state["nav_radio"] = page_name

if "nav_radio" not in st.session_state:
    st.session_state["nav_radio"] = "Beranda"

# ==============================================================================
# 4. PANEL NAVIGASI UTAMA (SIDEBAR)
# ==============================================================================

with st.sidebar:
    if LOGO_B64:
        st.markdown(
            f"""
            <div style="text-align: center; padding: 4px 0 10px 0;">
                <img src="data:image/png;base64,{LOGO_B64}" style="width: 135px; max-width: 100%; object-fit: contain; filter: drop-shadow(0 3px 10px rgba(16, 185, 129, 0.25));" alt="HydroCare Logo" />
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div style="margin-bottom: 12px; text-align: center;">
            <span class="status-badge badge-success" style="font-size: 0.72rem; letter-spacing: 0.5px;">
                SISTEM PAKAR HIDROPONIK
            </span>
            <p style="color: #94A3B8; font-size: 0.8rem; line-height: 1.4; margin: 8px 0 0 0;">
                Diagnosis penyakit tanaman Pakcoy dan Selada berbasis Forward Chaining dan Naïve Bayes.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    menu_selection = st.radio(
        "MENU NAVIGASI",
        options=MENU_OPTIONS,
        key="nav_radio",
    )

    st.markdown("---")

    # Informasi Basis Data
    st.markdown(
        """
        <div style="color: #94A3B8; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px;">
            Informasi Basis Data
        </div>
        <div style="background: rgba(15, 23, 42, 0.75); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 10px 12px; font-size: 0.78rem; color: #CBD5E1;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                <span style="color: #94A3B8;">Komoditas:</span> <strong>Pakcoy & Selada</strong>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                <span style="color: #94A3B8;">Basis Aturan:</span> <strong>8 Aturan Aktif</strong>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                <span style="color: #94A3B8;">Jumlah Gejala:</span> <strong>27 Parameter</strong>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 4px;">
                <span style="color: #94A3B8;">Kelas Penyakit:</span> <strong>10 Jenis</strong>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: #94A3B8;">Status Mesin:</span> <strong style="color: #34D399;">Siap Digunakan</strong>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("HydroCare • Sistem Informasi Agroteknologi")


# ==============================================================================
# 5. HALAMAN 1: BERANDA (HOME / LANDING PAGE)
# ==============================================================================

if menu_selection == "Beranda":

    # Hero Banner Beranda
    st.markdown(
        """
        <div class="hero-home">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 16px;">
                <div style="max-width: 860px;">
                    <span class="status-badge badge-success" style="margin-bottom: 8px;">
                        Platform Sistem Pakar Agroteknologi
                    </span>
                    <h1 style="color: #FFFFFF; font-size: 2.1rem; font-weight: 800; margin: 4px 0 10px 0; letter-spacing: -0.4px;">
                        HydroCare — Sistem Pakar Diagnosis Penyakit Tanaman Hidroponik
                    </h1>
                    <p style="color: #CBD5E1; font-size: 0.95rem; line-height: 1.6; margin: 0 0 16px 0;">
                        Selamat datang di <b>HydroCare</b>, sistem pendukung keputusan (<i>Decision Support System</i>) 
                        untuk membantu proses diagnosis penyakit pada tanaman hidroponik <b>Pakcoy</b> (<i>Brassica rapa subsp. chinensis</i>) 
                        dan <b>Selada</b> (<i>Lactuca sativa</i>). Menggabungkan penalaran deduktif <b>Forward Chaining</b> 
                        berbasis basis pengetahuan aturan ahli dan model probabilistik <b>Bernoulli Naïve Bayes</b> 
                        untuk penanganan gejala klinis di lapangan secara presisi, transparan, dan terarah.
                    </p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Tombol Aksi Cepat
    col_act1, col_act2, col_act3 = st.columns([2, 2, 3])
    with col_act1:
        st.button(
            "Mulai Diagnosis Sekarang",
            type="primary",
            use_container_width=True,
            on_click=set_nav_page,
            args=("Diagnosis Penyakit",),
        )
    with col_act2:
        st.button(
            "Monitoring Larutan Nutrisi",
            use_container_width=True,
            on_click=set_nav_page,
            args=("Parameter Kualitas Larutan Nutrisi",),
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # 4 Kartu Metrik Ringkas
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)
    with col_m1:
        st.markdown(
            """
            <div class="info-card" style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: #34D399; font-family: 'JetBrains Mono', monospace;">94.44%</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.88rem; margin: 2px 0;">Komoditas Pakcoy</div>
                <div style="color: #94A3B8; font-size: 0.75rem;">3 Penyakit • 9 Gejala</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m2:
        st.markdown(
            """
            <div class="info-card" style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: #38BDF8; font-family: 'JetBrains Mono', monospace;">83.33%</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.88rem; margin: 2px 0;">Komoditas Selada</div>
                <div style="color: #94A3B8; font-size: 0.75rem;">7 Penyakit • 18 Gejala</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m3:
        st.markdown(
            """
            <div class="info-card" style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: #FBBF24; font-family: 'JetBrains Mono', monospace;">8 Aturan</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.88rem; margin: 2px 0;">Forward Chaining</div>
                <div style="color: #94A3B8; font-size: 0.75rem;">Penalaran Deduktif Pasti</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_m4:
        st.markdown(
            """
            <div class="info-card" style="text-align: center;">
                <div style="font-size: 1.5rem; font-weight: 700; color: #A78BFA; font-family: 'JetBrains Mono', monospace;">&alpha; = 1.0</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.88rem; margin: 2px 0;">Bernoulli Naïve Bayes</div>
                <div style="color: #94A3B8; font-size: 0.75rem;">Laplace Smoothing</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Alur Kerja Sistem (4 Langkah)
    st.markdown("#### Alur Pemeriksaan Sistem (4 Tahap Sederhana)")

    col_s1, col_s2, col_s3, col_s4 = st.columns(4)

    with col_s1:
        st.markdown(
            """
            <div class="info-card" style="height: 100%; border-top: 3px solid #10B981;">
                <div style="color: #34D399; font-weight: 700; font-size: 0.82rem; margin-bottom: 4px;">TAHAP 1</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.95rem; margin-bottom: 6px;">Pilih Komoditas</div>
                <p style="color: #94A3B8; font-size: 0.82rem; line-height: 1.45; margin: 0;">
                    Tentukan jenis tanaman yang sedang dibudidayakan: <b>Pakcoy</b> atau <b>Selada</b>.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_s2:
        st.markdown(
            """
            <div class="info-card" style="height: 100%; border-top: 3px solid #38BDF8;">
                <div style="color: #38BDF8; font-weight: 700; font-size: 0.82rem; margin-bottom: 4px;">TAHAP 2</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.95rem; margin-bottom: 6px;">Observasi Gejala</div>
                <p style="color: #94A3B8; font-size: 0.82rem; line-height: 1.45; margin: 0;">
                    Amati perubahan fisik pada tanaman dan centang gejala pada daun, batang, atau perakaran.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_s3:
        st.markdown(
            """
            <div class="info-card" style="height: 100%; border-top: 3px solid #FBBF24;">
                <div style="color: #FBBF24; font-weight: 700; font-size: 0.82rem; margin-bottom: 4px;">TAHAP 3</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.95rem; margin-bottom: 6px;">Inferensi Hibrida</div>
                <p style="color: #94A3B8; font-size: 0.82rem; line-height: 1.45; margin: 0;">
                    Sistem mengevaluasi aturan Forward Chaining sekaligus mengkalkulasi probabilitas Naïve Bayes.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_s4:
        st.markdown(
            """
            <div class="info-card" style="height: 100%; border-top: 3px solid #A78BFA;">
                <div style="color: #A78BFA; font-weight: 700; font-size: 0.82rem; margin-bottom: 4px;">TAHAP 4</div>
                <div style="color: #F8FAFC; font-weight: 600; font-size: 0.95rem; margin-bottom: 6px;">Rekomendasi Tindakan</div>
                <p style="color: #94A3B8; font-size: 0.82rem; line-height: 1.45; margin: 0;">
                    Dapatkan vonis penyakit, persentase kepastian, status kesesuaian, serta SOP penanganan teknis.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Keunggulan Dua Metode
    st.markdown("#### Mengapa Menggunakan Pendekatan Hibrida?")

    col_h1, col_h2 = st.columns(2)

    with col_h1:
        st.markdown(
            """
            <div class="info-card" style="height: 100%;">
                <h5 style="color: #34D399; margin: 0 0 6px 0;">Forward Chaining (Kepastian Berbasis Aturan)</h5>
                <p style="color: #CBD5E1; font-size: 0.85rem; line-height: 1.5; margin-bottom: 8px;">
                    Mencocokkan gejala pengguna dengan basis aturan implikasi produksi (<i>IF-THEN</i>). 
                    Metode ini memberikan kepastian deterministik yang mutlak apabila seluruh premis terpenuhi 100%. 
                    Setiap hasil kesimpulan dapat ditelusuri pohon logikanya secara transparan.
                </p>
                <div style="color: #94A3B8; font-size: 0.78rem;">
                    <b>Kelebihan:</b> Tidak ada sifat <i>black box</i>; kesimpulan memiliki dasar logis yang kuat.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_h2:
        st.markdown(
            """
            <div class="info-card" style="height: 100%;">
                <h5 style="color: #38BDF8; margin: 0 0 6px 0;">Bernoulli Naïve Bayes (Fleksibilitas Probabilistik)</h5>
                <p style="color: #CBD5E1; font-size: 0.85rem; line-height: 1.5; margin-bottom: 8px;">
                    Memodelkan kehadiran gejala sebagai variabel biner menggunakan Teorema Bayes. 
                    Sangat tangguh ketika tanaman baru berada pada fase awal serangan penyakit (aturan belum terpenuhi utuh), 
                    sehingga sistem tetap mampu menghasilkan estimasi penyakit beserta peringkat probabilitasnya.
                </p>
                <div style="color: #94A3B8; font-size: 0.78rem;">
                    <b>Kelebihan:</b> Sistem tidak pernah buntu dan selalu memberikan indikasi awal bagi petani.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==============================================================================
# 6. HALAMAN 2: DIAGNOSIS PENYAKIT (MODUL UTAMA)
# ==============================================================================

elif menu_selection == "Diagnosis Penyakit":

    st.markdown(
        render_banner(
            "Diagnosis Penyakit Tanaman Hidroponik",
            "Identifikasi klinis patologi tanaman Pakcoy dan Selada berdasarkan observasi gejala fisik menggunakan inferensi Forward Chaining dan model probabilistik Bernoulli Naïve Bayes."
        ),
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------------------------
    # LANGKAH 1: PILIH TANAMAN
    # --------------------------------------------------------------------------
    st.markdown("##### 1. Pemilihan Komoditas Tanaman")

    pilihan_tanaman = st.radio(
        "Pilih Komoditas:",
        options=["Pakcoy", "Selada"],
        format_func=lambda x: "🥬 Pakcoy (Brassica rapa subsp. chinensis) — 3 Penyakit, 9 Gejala" if x == "Pakcoy" else "🥗 Selada (Lactuca sativa) — 7 Penyakit, 18 Gejala",
        horizontal=True,
        index=0 if st.session_state.active_plant == "Pakcoy" else 1,
        label_visibility="collapsed"
    )

    if pilihan_tanaman != st.session_state.active_plant:
        st.session_state.active_plant = pilihan_tanaman
        st.session_state.selected_symptoms = []
        st.session_state.last_diagnosis = None
        st.rerun()

    tanaman_aktif = st.session_state.active_plant
    df_gejala_tanaman = get_gejala(tanaman_aktif)

    # --------------------------------------------------------------------------
    # SKENARIO PENGUJIAN KLINIS (PILIHAN CEPAT)
    # --------------------------------------------------------------------------
    with st.expander(f"Gunakan Sampel Skenario Kasus Uji ({tanaman_aktif})", expanded=False):
        presets = PRESET_DIAGNOSIS.get(tanaman_aktif, [])
        preset_names = ["-- Pilih Skenario Kasus --"] + [p["judul"] for p in presets]
        
        col_pre1, col_pre2 = st.columns([3, 1])
        with col_pre1:
            selected_preset_name = st.selectbox(
                "Daftar Skenario:",
                options=preset_names,
                label_visibility="collapsed"
            )
        with col_pre2:
            muat_skenario = st.button("Muat Skenario", use_container_width=True, disabled=(selected_preset_name == "-- Pilih Skenario Kasus --"))

        if muat_skenario and selected_preset_name != "-- Pilih Skenario Kasus --":
            target_preset = next(p for p in presets if p["judul"] == selected_preset_name)
            st.session_state.selected_symptoms = target_preset["gejala"].copy()
            for row in df_gejala_tanaman.itertuples():
                st.session_state[f"chk_v4_{row.kode_gejala}"] = row.kode_gejala in st.session_state.selected_symptoms
            st.session_state.last_diagnosis = None
            st.success(f"Berhasil memuat skenario: {target_preset['judul']} (Target: {target_preset['target']})")
            st.rerun()

    # --------------------------------------------------------------------------
    # LANGKAH 2: OBSERVASI DAN PEMILIHAN GEJALA
    # --------------------------------------------------------------------------
    st.markdown("##### 2. Observasi dan Pemilihan Gejala")

    # Toolbar Ringkasan & Reset
    col_stat, col_reset = st.columns([4, 1])
    with col_stat:
        jml_terpilih = len(st.session_state.selected_symptoms)
        if jml_terpilih == 0:
            st.info("Pilih satu atau beberapa gejala fisik yang teramati pada tanaman di bawah ini.")
        else:
            st.success(f"Gejala Terpilih ({jml_terpilih} parameter): {', '.join(st.session_state.selected_symptoms)}")

    with col_reset:
        if st.button("Hapus Pilihan", use_container_width=True, disabled=(jml_terpilih == 0)):
            st.session_state.selected_symptoms = []
            for row in df_gejala_tanaman.itertuples():
                st.session_state[f"chk_v4_{row.kode_gejala}"] = False
            st.session_state.last_diagnosis = None
            st.rerun()

    # Filter organ menggunakan satu daftar checkbox aktif agar tiap gejala
    # hanya memiliki satu widget Streamlit dan state-nya tidak saling bertabrakan.
    organ_categories = ["Semua Bagian"] + sorted(list({
        METADATA_GEJALA.get(row["kode_gejala"], {}).get("organ", "Umum")
        for _, row in df_gejala_tanaman.iterrows()
    }))
    organ_aktif = st.selectbox(
        "Filter bagian tanaman:",
        options=organ_categories,
        key="filter_organ_diagnosis",
    )

    filtered_gejala = []
    for _, row in df_gejala_tanaman.iterrows():
        kode = row["kode_gejala"]
        nama = row["nama_gejala"]
        meta = METADATA_GEJALA.get(kode, {"organ": "Umum", "deskripsi": nama})
        if organ_aktif == "Semua Bagian" or meta["organ"] == organ_aktif:
            filtered_gejala.append((kode, nama, meta))

    col_left, col_right = st.columns(2)
    half = (len(filtered_gejala) + 1) // 2

    for idx, (kode, nama, meta) in enumerate(filtered_gejala):
        target_col = col_left if idx < half else col_right
        with target_col:
            checked = st.checkbox(
                f"**[{kode}]** {nama}",
                value=kode in st.session_state.selected_symptoms,
                key=f"chk_v4_{kode}",
                help=f"Bagian: {meta['organ']} | Keterangan: {meta['deskripsi']}",
            )
            if checked and kode not in st.session_state.selected_symptoms:
                st.session_state.selected_symptoms.append(kode)
                st.session_state.last_diagnosis = None
            elif not checked and kode in st.session_state.selected_symptoms:
                st.session_state.selected_symptoms.remove(kode)
                st.session_state.last_diagnosis = None
    st.markdown("<br>", unsafe_allow_html=True)

    # --------------------------------------------------------------------------
    # LANGKAH 3: TOMBOL EKSEKUSI DIAGNOSIS
    # --------------------------------------------------------------------------
    col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
    with col_b2:
        eksekusi_diagnosis = st.button(
            "Proses Diagnosis",
            type="primary",
            use_container_width=True,
            disabled=(len(st.session_state.selected_symptoms) == 0)
        )

    if eksekusi_diagnosis:
        with st.spinner("Memproses pencocokan aturan dan kalkulasi probabilitas..."):
            try:
                hasil = diagnosis_hydrocare(
                    tanaman_aktif,
                    st.session_state.selected_symptoms
                )
                st.session_state.last_diagnosis = hasil

                log_entry = {
                    "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "tanaman": tanaman_aktif,
                    "gejala": list(st.session_state.selected_symptoms),
                    "prediksi": str(hasil["prediksi"]),
                    "nama_penyakit": hasil["nama_penyakit"],
                    "kesesuaian": hasil["kesesuaian"],
                    "top_probabilitas": float(hasil["probabilitas"].iloc[0]["probabilitas"]),
                }
                st.session_state.history.insert(0, log_entry)

            except Exception as e:
                st.error(f"Gagal memproses diagnosis: {str(e)}")

    # --------------------------------------------------------------------------
    # LANGKAH 4: HASIL DIAGNOSIS LENGKAP
    # --------------------------------------------------------------------------
    if st.session_state.last_diagnosis is not None:
        hasil = st.session_state.last_diagnosis
        prediksi_kode = str(hasil["prediksi"])
        nama_penyakit = hasil["nama_penyakit"]
        aturan_cocok = hasil["aturan_cocok"]
        kesesuaian_teks = hasil["kesesuaian"]
        df_prob = hasil["probabilitas"]
        top_prob = df_prob.iloc[0]["probabilitas"]

        detail_info = DETAIL_PENYAKIT.get(prediksi_kode, {
            "nama": nama_penyakit,
            "nama_latin": "Patogen Hidroponik",
            "tipe_patogen": "Patogen Tular-Air",
            "deskripsi": "Informasi patologi tanaman belum tersedia.",
            "faktor_pemicu": ["Kondisi lingkungan larutan nutrisi kurang seimbang"],
            "tindakan_darurat": ["Isolasi tanaman yang bergejala"],
            "solusi_hidroponik": ["Lakukan pengujian pH, PPM, dan suhu larutan"],
            "pencegahan_berkelanjutan": "Sanitasi instalasi secara berkala antar siklus panen.",
            "sumber": "Literatur Agrikultur"
        })

        st.markdown("<br><hr>", unsafe_allow_html=True)
        st.markdown("#### Hasil Evaluasi Diagnosis")

        # Indikator Kesesuaian Metode
        if "konsisten" in kesesuaian_teks.lower():
            st.markdown(
                f"""
                <div style="background: rgba(16, 185, 129, 0.12); border: 1px solid rgba(16, 185, 129, 0.4); border-radius: 8px; padding: 12px 16px; margin-bottom: 14px;">
                    <div style="color: #34D399; font-weight: 700; font-size: 0.92rem; margin-bottom: 2px;">
                        Kesesuaian Tinggi (Konsisten)
                    </div>
                    <div style="color: #CBD5E1; font-size: 0.85rem; line-height: 1.45;">
                        {kesesuaian_teks} Seluruh premis aturan Forward Chaining terpenuhi secara lengkap dan sejalan dengan estimasi probabilitas Naïve Bayes tertinggi.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        elif "tidak ada aturan" in kesesuaian_teks.lower():
            st.markdown(
                f"""
                <div style="background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.4); border-radius: 8px; padding: 12px 16px; margin-bottom: 14px;">
                    <div style="color: #FBBF24; font-weight: 700; font-size: 0.92rem; margin-bottom: 2px;">
                        Estimasi Berdasarkan Model Naïve Bayes
                    </div>
                    <div style="color: #CBD5E1; font-size: 0.85rem; line-height: 1.45;">
                        {kesesuaian_teks} Belum ada aturan Forward Chaining yang terpenuhi 100%. Sistem menampilkan estimasi kemungkinan penyakit berdasarkan pola gejala yang teramati menggunakan model Naïve Bayes.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div style="background: rgba(244, 63, 94, 0.12); border: 1px solid rgba(244, 63, 94, 0.4); border-radius: 8px; padding: 12px 16px; margin-bottom: 14px;">
                    <div style="color: #FB7185; font-weight: 700; font-size: 0.92rem; margin-bottom: 2px;">
                        Perhatian: Terdapat Perbedaan Indikasi Metode
                    </div>
                    <div style="color: #CBD5E1; font-size: 0.85rem; line-height: 1.45;">
                        {kesesuaian_teks} Hasil penelusuran aturan dan estimasi probabilitas mengarah pada kesimpulan yang berbeda. Periksa kembali gejala klinis tanaman Anda.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        col_res_main, col_res_stat = st.columns([3, 1])

        with col_res_main:
            st.markdown(
                f"""
                <div class="info-card" style="margin-bottom: 0;">
                    <span class="status-badge badge-info" style="margin-bottom: 6px;">
                        Kode: {prediksi_kode} • Komoditas: {tanaman_aktif}
                    </span>
                    <h3 style="margin: 4px 0 2px 0; color: #FFFFFF; font-size: 1.5rem; font-weight: 700;">
                        {nama_penyakit}
                    </h3>
                    <div style="color: #38BDF8; font-style: italic; font-size: 0.9rem; margin-bottom: 8px;">
                        {detail_info.get('nama_latin', '')} — {detail_info.get('tipe_patogen', '')}
                    </div>
                    <p style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.5; margin: 0;">
                        {detail_info.get('deskripsi', '')}
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col_res_stat:
            st.markdown(
                f"""
                <div class="info-card" style="text-align: center; height: 100%; display: flex; flex-direction: column; justify-content: center; align-items: center; margin-bottom: 0;">
                    <div style="color: #94A3B8; font-size: 0.75rem; text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px;">
                        Kepastian Bayes
                    </div>
                    <div style="color: #34D399; font-size: 2rem; font-weight: 700; font-family: 'JetBrains Mono', monospace; line-height: 1.2; margin: 4px 0;">
                        {top_prob:.2f}%
                    </div>
                    <span class="status-badge badge-success" style="font-size: 0.72rem;">
                        Probabilitas Dominan
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)

        tab_analisis, tab_fc, tab_solusi, tab_laporan = st.tabs([
            "Distribusi Probabilitas",
            "Evaluasi Aturan (Forward Chaining)",
            "Rekomendasi Penanganan Agroteknologi",
            "Laporan Hasil Pemeriksaan",
        ])

        with tab_analisis:
            st.markdown("##### Peringkat Probabilitas Penyakit (Model Bernoulli Naïve Bayes)")
            
            df_chart = df_prob.copy()
            nama_map = dict(zip(data_penyakit["kode_penyakit"], data_penyakit["nama_penyakit"]))
            df_chart["nama_lengkap"] = df_chart["kode_penyakit"].map(lambda k: f"{k} — {nama_map.get(k, k)}")

            fig = px.bar(
                df_chart.sort_values("probabilitas", ascending=True),
                x="probabilitas",
                y="nama_lengkap",
                orientation="h",
                text="probabilitas",
                labels={"probabilitas": "Probabilitas (%)", "nama_lengkap": "Penyakit"},
                color="probabilitas",
                color_continuous_scale=[[0, "#0F172A"], [0.3, "#065F46"], [0.7, "#10B981"], [1.0, "#34D399"]],
            )

            fig.update_traces(
                texttemplate='%{text:.2f}%',
                textposition='outside',
                marker_line_color='#34D399',
                marker_line_width=1,
                opacity=0.9
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(15, 23, 42, 0.3)",
                plot_bgcolor="rgba(15, 23, 42, 0.3)",
                height=280 if tanaman_aktif == "Pakcoy" else 380,
                margin=dict(l=10, r=30, t=10, b=10),
                xaxis=dict(range=[0, max(100, top_prob + 10)], showgrid=True, gridcolor="rgba(51, 65, 85, 0.3)"),
                yaxis=dict(showgrid=False),
                coloraxis_showscale=False,
                font=dict(family="Plus Jakarta Sans", color="#CBD5E1", size=11)
            )

            st.plotly_chart(fig, use_container_width=True)

            df_table_prob = df_chart[["kode_penyakit", "nama_lengkap", "probabilitas"]].copy()
            df_table_prob.columns = ["Kode Penyakit", "Nama Penyakit", "Probabilitas (%)"]
            df_table_prob["Probabilitas (%)"] = df_table_prob["Probabilitas (%)"].map("{:.4f}%".format)
            st.dataframe(df_table_prob, use_container_width=True, hide_index=True)

        with tab_fc:
            st.markdown("##### Penelusuran Aturan Produksi (Rule-Based Inference)")
            aturan_tanaman = data_aturan[data_aturan["tanaman"] == tanaman_aktif]

            for _, rule_row in aturan_tanaman.iterrows():
                r_kode = rule_row["kode_aturan"]
                r_penyakit = rule_row["kode_penyakit"]
                r_penyakit_nama = data_penyakit[data_penyakit["kode_penyakit"] == r_penyakit]["nama_penyakit"].values[0] if len(data_penyakit[data_penyakit["kode_penyakit"] == r_penyakit]) > 0 else r_penyakit
                r_gejala_list = [g.strip() for g in rule_row["gejala"].split(",")]

                gejala_cocok = [g for g in r_gejala_list if g in st.session_state.selected_symptoms]
                gejala_hilang = [g for g in r_gejala_list if g not in st.session_state.selected_symptoms]
                is_fired = len(gejala_hilang) == 0
                match_pct = (len(gejala_cocok) / len(r_gejala_list)) * 100

                card_border = "1px solid #10B981" if is_fired else "1px solid rgba(51, 65, 85, 0.4)"
                status_html = (
                    '<span class="status-badge badge-success">Aturan Terpenuhi (Fired)</span>'
                    if is_fired
                    else f'<span class="status-badge badge-warning">Kecocokan Parsial ({match_pct:.0f}%)</span>'
                )

                st.markdown(
                    f"""
                    <div style="background: rgba(30, 41, 59, 0.4); border: {card_border}; border-radius: 8px; padding: 12px 16px; margin-bottom: 10px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; flex-wrap: wrap; gap: 8px;">
                            <div style="color: #F8FAFC; font-weight: 600; font-size: 0.92rem;">
                                {r_kode} &rarr; {r_penyakit} ({r_penyakit_nama})
                            </div>
                            <div>{status_html}</div>
                        </div>
                        <div style="font-size: 0.82rem; color: #CBD5E1; margin-bottom: 5px;">
                            <b>Premis yang Dibutuhkan:</b> {', '.join(r_gejala_list)}
                        </div>
                        <div style="display: flex; gap: 14px; font-size: 0.78rem; flex-wrap: wrap;">
                            <span style="color: #34D399;">Gejala Sesuai ({len(gejala_cocok)}): {', '.join(gejala_cocok) if gejala_cocok else 'Tidak ada'}</span>
                            <span style="color: #FB7185;">Gejala Belum Ada ({len(gejala_hilang)}): {', '.join(gejala_hilang) if gejala_hilang else 'Seluruh premis terpenuhi'}</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with tab_solusi:
            st.markdown(f"##### Rekomendasi Penanganan Teknis: {nama_penyakit}")

            col_s1, col_s2 = st.columns(2)

            with col_s1:
                st.markdown(
                    """
                    <div class="info-card" style="border-left: 3px solid #FB7185;">
                        <div style="color: #FB7185; font-weight: 700; margin-bottom: 6px; font-size: 0.88rem;">
                            1. Tindakan Segera (Isolasi & Sanitasi)
                        </div>
                    """,
                    unsafe_allow_html=True
                )
                for step in detail_info.get("tindakan_darurat", []):
                    st.markdown(f"- {step}")
                st.markdown("</div>", unsafe_allow_html=True)

                st.markdown(
                    """
                    <div class="info-card" style="border-left: 3px solid #FBBF24;">
                        <div style="color: #FBBF24; font-weight: 700; margin-bottom: 6px; font-size: 0.88rem;">
                            2. Faktor Lingkungan Pemicu
                        </div>
                    """,
                    unsafe_allow_html=True
                )
                for fktr in detail_info.get("faktor_pemicu", []):
                    st.markdown(f"- {fktr}")
                st.markdown("</div>", unsafe_allow_html=True)

            with col_s2:
                st.markdown(
                    """
                    <div class="info-card" style="border-left: 3px solid #34D399;">
                        <div style="color: #34D399; font-weight: 700; margin-bottom: 6px; font-size: 0.88rem;">
                            3. Penanganan Teknis Sistem & Larutan Nutrisi
                        </div>
                    """,
                    unsafe_allow_html=True
                )
                for sol in detail_info.get("solusi_hidroponik", []):
                    st.markdown(f"- {sol}")
                st.markdown("</div>", unsafe_allow_html=True)

                st.markdown(
                    f"""
                    <div class="info-card" style="border-left: 3px solid #38BDF8;">
                        <div style="color: #38BDF8; font-weight: 700; margin-bottom: 6px; font-size: 0.88rem;">
                            4. Tindakan Preventif Siklus Tanam Berikutnya
                        </div>
                        <p style="color: #CBD5E1; font-size: 0.84rem; line-height: 1.45; margin: 0;">
                            {detail_info.get('pencegahan_berkelanjutan', '')}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with tab_laporan:
            st.markdown("##### Ringkasan Laporan Hasil Pemeriksaan")

            laporan_text = f"""=======================================================
HYDROCARE — LAPORAN DIAGNOSIS PENYAKIT TANAMAN HIDROPONIK
=======================================================
Waktu Pemeriksaan : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Komoditas Tanaman : {tanaman_aktif}
-------------------------------------------------------
HASIL IDENTIFIKASI
-------------------------------------------------------
Kode Penyakit     : {prediksi_kode}
Nama Penyakit     : {nama_penyakit}
Patogen Penyebab  : {detail_info.get('nama_latin', '-')}
Klasifikasi       : {detail_info.get('tipe_patogen', '-')}
Probabilitas Bayes: {top_prob:.2f}%
Status Inferensi  : {kesesuaian_teks}
-------------------------------------------------------
GEJALA YANG TERAMATI ({len(st.session_state.selected_symptoms)} Gejala):
"""
            for g_code in st.session_state.selected_symptoms:
                g_meta = METADATA_GEJALA.get(g_code, {})
                g_nama = df_gejala_tanaman[df_gejala_tanaman["kode_gejala"] == g_code]["nama_gejala"].values[0] if len(df_gejala_tanaman[df_gejala_tanaman["kode_gejala"] == g_code]) > 0 else g_code
                laporan_text += f"- [{g_code}] {g_nama} (Bagian: {g_meta.get('organ', 'Umum')})\n"

            laporan_text += f"""-------------------------------------------------------
DISTRIBUSI PROBABILITAS LENGKAP:
"""
            for _, r in df_prob.iterrows():
                laporan_text += f"- {r['kode_penyakit']}: {r['probabilitas']:.2f}%\n"

            laporan_text += f"""-------------------------------------------------------
TINDAKAN SEGERA:
"""
            for td in detail_info.get("tindakan_darurat", []):
                laporan_text += f"* {td}\n"

            laporan_text += f"""-------------------------------------------------------
REKOMENDASI SISTEM LARUTAN:
"""
            for sh in detail_info.get("solusi_hidroponik", []):
                laporan_text += f"* {sh}\n"

            laporan_text += """=======================================================
Dokumen Resmi Sistem Pakar HydroCare
======================================================="""

            st.text_area("Pratinjau Dokumen:", value=laporan_text, height=220)

            col_dl1, col_dl2 = st.columns(2)
            with col_dl1:
                st.download_button(
                    label="Unduh Laporan (.txt)",
                    data=laporan_text,
                    file_name=f"Laporan_HydroCare_{tanaman_aktif}_{prediksi_kode}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain",
                    use_container_width=True
                )
            with col_dl2:
                st.download_button(
                    label="Unduh Data Probabilitas (.csv)",
                    data=df_prob.to_csv(index=False),
                    file_name=f"Probabilitas_{tanaman_aktif}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )


# ==============================================================================
# 7. HALAMAN 3: METODOLOGI & BASIS ATURAN
# ==============================================================================

elif menu_selection == "Metodologi & Basis Aturan":

    st.markdown(
        render_banner(
            "Metodologi dan Logika Sistem",
            "Penjelasan landasan ilmiah kombinasi metode penalaran berbasis aturan (Forward Chaining) dan estimasi probabilistik (Bernoulli Naïve Bayes) pada sistem pakar HydroCare."
        ),
        unsafe_allow_html=True,
    )

    col_m1, col_m2 = st.columns(2)

    with col_m1:
        st.markdown(
            """
            <div class="info-card" style="border-top: 3px solid #10B981; height: 100%;">
                <h4 style="color: #34D399; margin: 0 0 8px 0; font-size: 1.05rem;">1. Metode Forward Chaining</h4>
                <p style="color: #CBD5E1; font-size: 0.86rem; line-height: 1.55;">
                    Forward Chaining adalah metode inferensi yang bergerak maju dari sekumpulan fakta yang diketahui menuju kesimpulan akhir:
                </p>
                <div style="background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 6px; padding: 8px 12px; margin: 8px 0;">
                    <code style="color: #38BDF8; font-size: 0.82rem;">IF (Gejala_1 ∧ Gejala_2 ∧ ... ∧ Gejala_n) THEN Penyakit</code>
                </div>
                <div style="color: #94A3B8; font-size: 0.8rem; line-height: 1.45;">
                    <b>Karakteristik dalam sistem:</b> Memberikan kepastian deterministik apabila seluruh premis aturan terpenuhi seutuhnya oleh observasi pengguna.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_m2:
        st.markdown(
            """
            <div class="info-card" style="border-top: 3px solid #38BDF8; height: 100%;">
                <h4 style="color: #38BDF8; margin: 0 0 8px 0; font-size: 1.05rem;">2. Metode Bernoulli Naïve Bayes</h4>
                <p style="color: #CBD5E1; font-size: 0.86rem; line-height: 1.55;">
                    Model Bernoulli Naïve Bayes merepresentasikan kehadiran gejala sebagai variabel biner (1 = ada, 0 = tidak ada):
                </p>
                <div style="background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 6px; padding: 8px 12px; margin: 8px 0;">
                    <code style="color: #34D399; font-size: 0.8rem;">P(C_k | X) ∝ P(C_k) × ∏ [ P(x_i | C_k)^x_i × (1 - P(x_i | C_k))^(1 - x_i) ]</code>
                </div>
                <div style="color: #94A3B8; font-size: 0.8rem; line-height: 1.45;">
                    <b>Karakteristik dalam sistem:</b> Menerapkan Laplace Smoothing (&alpha; = 1.0) untuk menghasilkan peringkat probabilitas saat aturan belum terpenuhi lengkap.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Kinerja Model pada Dataset Literatur")

    col_e1, col_e2, col_e3 = st.columns([1, 1, 2])
    with col_e1:
        st.markdown(
            """
            <div style="background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 14px; text-align: center;">
                <div style="font-size: 1.7rem; font-weight: 700; color: #34D399; font-family: 'JetBrains Mono', monospace;">94.44%</div>
                <div style="color: #94A3B8; font-size: 0.78rem; text-transform: uppercase; font-weight: 600; margin-top: 2px;">Akurasi Model Pakcoy</div>
                <span class="status-badge badge-success" style="margin-top: 6px; font-size: 0.72rem;">3 Kelas Penyakit</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_e2:
        st.markdown(
            """
            <div style="background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 14px; text-align: center;">
                <div style="font-size: 1.7rem; font-weight: 700; color: #38BDF8; font-family: 'JetBrains Mono', monospace;">83.33%</div>
                <div style="color: #94A3B8; font-size: 0.78rem; text-transform: uppercase; font-weight: 600; margin-top: 2px;">Akurasi Model Selada</div>
                <span class="status-badge badge-info" style="margin-top: 6px; font-size: 0.72rem;">7 Kelas Penyakit</span>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_e3:
        st.markdown(
            """
            <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 12px 16px; font-size: 0.82rem; color: #CBD5E1; line-height: 1.5;">
                <strong style="color: #F8FAFC;">Catatan Metodologi:</strong><br>
                Model Naïve Bayes dilatih menggunakan dataset sintetis yang disusun berdasarkan pola kepustakaan ilmiah 
                (Tarigan et al., 2022 dan Minfo Polgan, 2024). Nilai akurasi ini merupakan hasil evaluasi terkontrol 
                dan berfungsi sebagai instrumen pendukung keputusan (Decision Support System).
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Matriks Basis Aturan Forward Chaining (8 Aturan Aktif)")

    df_aturan_view = data_aturan.copy()
    nama_map = dict(zip(data_penyakit["kode_penyakit"], data_penyakit["nama_penyakit"]))
    df_aturan_view["nama_penyakit"] = df_aturan_view["kode_penyakit"].map(nama_map)
    df_aturan_view = df_aturan_view[["kode_aturan", "tanaman", "kode_penyakit", "nama_penyakit", "gejala"]]
    df_aturan_view.columns = ["Kode Aturan", "Komoditas", "Kode Penyakit", "Nama Penyakit", "Premis Gejala"]

    st.dataframe(df_aturan_view, use_container_width=True, hide_index=True)


# ==============================================================================
# 8. HALAMAN 4: KATALOG PENYAKIT & GEJALA
# ==============================================================================

elif menu_selection == "Katalog Penyakit & Gejala":

    st.markdown(
        render_banner(
            "Katalog Penyakit dan Gejala Patologis",
            "Dokumentasi terstruktur mengenai 10 jenis penyakit tanaman, 27 gejala klinis, serta 29 relasi keterkaitan pada komoditas Pakcoy dan Selada hidroponik."
        ),
        unsafe_allow_html=True,
    )

    tab_p, tab_g, tab_r = st.tabs([
        "Daftar Penyakit (10 Jenis)",
        "Daftar Gejala (27 Parameter)",
        "Matriks Relasi Gejala dan Penyakit"
    ])

    with tab_p:
        filter_p_tanaman = st.radio(
            "Filter Komoditas:",
            options=["Semua", "Pakcoy", "Selada"],
            horizontal=True
        )

        for p_code, p_info in DETAIL_PENYAKIT.items():
            if filter_p_tanaman != "Semua" and p_info["tanaman"] != filter_p_tanaman:
                continue

            with st.expander(f"[{p_code}] {p_info['nama']} — Komoditas: {p_info['tanaman']} ({p_info['nama_latin']})"):
                col_k1, col_k2 = st.columns([2, 1])
                with col_k1:
                    st.markdown(f"**Deskripsi Klinis:**\n{p_info['deskripsi']}")
                    st.markdown(f"**Faktor Pemicu:**\n" + "\n".join([f"- {f}" for f in p_info['faktor_pemicu']]))
                    st.markdown(f"**Penanganan Agroteknologi:**\n" + "\n".join([f"- {s}" for s in p_info['solusi_hidroponik']]))
                with col_k2:
                    st.markdown(
                        f"""
                        <div style="background: rgba(15, 23, 42, 0.8); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 12px;">
                            <div style="color: #94A3B8; font-size: 0.72rem; text-transform: uppercase;">Klasifikasi Patogen:</div>
                            <div style="color: #38BDF8; font-weight: 600; margin-bottom: 6px; font-size: 0.85rem;">{p_info['tipe_patogen']}</div>
                            <div style="color: #94A3B8; font-size: 0.72rem; text-transform: uppercase;">Sumber Literatur:</div>
                            <div style="color: #CBD5E1; font-size: 0.82rem;">{p_info['sumber']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    with tab_g:
        st.markdown("##### Parameter Gejala Patologis Tanaman")
        df_g_display = []
        for _, r in data_gejala.iterrows():
            g_code = r["kode_gejala"]
            g_tan = r["tanaman"]
            g_nm = r["nama_gejala"]
            meta = METADATA_GEJALA.get(g_code, {})
            df_g_display.append({
                "Kode": g_code,
                "Komoditas": g_tan,
                "Bagian Organ": meta.get("organ", "Umum"),
                "Nama Gejala": g_nm,
                "Keterangan Fisik": meta.get("deskripsi", g_nm)
            })

        st.dataframe(pd.DataFrame(df_g_display), use_container_width=True, hide_index=True)

    with tab_r:
        st.markdown("##### Matriks 29 Relasi Gejala dan Penyakit")
        df_rel_display = data_relasi.copy()
        df_rel_display["nama_penyakit"] = df_rel_display["kode_penyakit"].map(dict(zip(data_penyakit["kode_penyakit"], data_penyakit["nama_penyakit"])))
        df_rel_display["nama_gejala"] = df_rel_display["kode_gejala"].map(dict(zip(data_gejala["kode_gejala"], data_gejala["nama_gejala"])))
        df_rel_display = df_rel_display[["kode_aturan", "tanaman", "kode_penyakit", "nama_penyakit", "kode_gejala", "nama_gejala"]]
        df_rel_display.columns = ["Kode Aturan", "Komoditas", "Kode Penyakit", "Nama Penyakit", "Kode Gejala", "Nama Gejala"]
        st.dataframe(df_rel_display, use_container_width=True, hide_index=True)


# ==============================================================================
# 9. HALAMAN 5: PARAMETER LARUTAN NUTRISI
# ==============================================================================

elif menu_selection == "Parameter Kualitas Larutan Nutrisi":

    st.markdown(
        render_banner(
            "Monitoring Kualitas Larutan Nutrisi Hidroponik",
            "Pemeriksaan toleransi parameter fisika-kimia larutan nutrisi (pH, PPM/EC, dan suhu air tandon) untuk meminimalkan risiko perkembangan patogen tular-air pada instalasi hidroponik."
        ),
        unsafe_allow_html=True,
    )

    tab_calc, tab_param, tab_sop = st.tabs([
        "Evaluasi Parameter Larutan Tandon",
        "Standar Baku Komoditas",
        "SOP Sanitasi & Disinfeksi Sistem"
    ])

    with tab_calc:
        st.markdown("##### Formulir Pemeriksaan Kualitas Larutan")

        col_c1, col_c2 = st.columns(2)

        with col_c1:
            tanaman_calc = st.selectbox("Komoditas yang Dibudidayakan:", options=["Pakcoy", "Selada"])
            param_ref = PARAMETER_HIDROPONIK[tanaman_calc]

            ph_input = st.slider("Derajat Keasaman (pH Larutan):", min_value=4.0, max_value=9.0, value=6.2, step=0.1)
            ppm_input = st.slider("Konsentrasi Larutan (PPM):", min_value=200, max_value=1800, value=850 if tanaman_calc == "Pakcoy" else 700, step=25)
            suhu_input = st.slider("Suhu Air Tandon Nutrisi (°C):", min_value=15.0, max_value=36.0, value=23.0, step=0.5)

        with col_c2:
            st.markdown(f"###### Status Analisis: {tanaman_calc}")

            if ph_input < param_ref["ph_min"]:
                ph_status = '<span class="status-badge badge-warning">Terlalu Asam</span>'
                ph_sol = f"Gunakan larutan <b>pH UP</b> (KOH) secara bertahap untuk menaikkan pH ke kisaran {param_ref['ph_ideal']}."
            elif ph_input > param_ref["ph_max"]:
                ph_status = '<span class="status-badge badge-warning">Terlalu Basa</span>'
                ph_sol = f"Gunakan larutan <b>pH DOWN</b> (H3PO4/HNO3) untuk menurunkan pH ke kisaran {param_ref['ph_ideal']}."
            else:
                ph_status = '<span class="status-badge badge-success">Optimal</span>'
                ph_sol = "Derajat keasaman larutan berada dalam rentang efisiensi penyerapan unsur hara maksimal."

            if ppm_input < param_ref["ppm_min"]:
                ppm_status = '<span class="status-badge badge-warning">Terlalu Encer</span>'
                ppm_sol = f"Tambahkan pekatan pupuk AB Mix proporsional hingga mencapai target {param_ref['ppm_ideal']}."
            elif ppm_input > param_ref["ppm_max"]:
                ppm_status = '<span class="status-badge badge-danger">Terlalu Pekat</span>'
                ppm_sol = "Tambahkan air baku steril untuk mengencerkan larutan dan mencegah stres osmotik."
            else:
                ppm_status = '<span class="status-badge badge-success">Optimal</span>'
                ppm_sol = "Konsentrasi garam mineral berada pada ambang baku ideal."

            if suhu_input > 25.0:
                suhu_status = '<span class="status-badge badge-danger">Perhatian: Suhu Berisiko Patogen</span>'
                suhu_sol = "Suhu air > 25°C menurunkan kelarutan oksigen (DO) dan memicu perkembangbiakan Pythium serta Erwinia. Dinginkan tandon air."
            elif suhu_input < 17.0:
                suhu_status = '<span class="status-badge badge-warning">Suhu Di Bawah Standar</span>'
                suhu_sol = "Laju metabolisme dan serapan hara perakaran melambat."
            else:
                suhu_status = '<span class="status-badge badge-success">Suhu Normal</span>'
                suhu_sol = "Kandungan oksigen terlarut (Dissolved Oxygen) terjaga stabil."

            st.markdown(
                f"""
                <div class="info-card">
                    <div style="margin-bottom: 8px;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong>Parameter pH: {ph_input}</strong> {ph_status}
                        </div>
                        <div style="color: #94A3B8; font-size: 0.78rem; margin-top: 2px;">{ph_sol}</div>
                    </div>
                    <hr style="border-color: rgba(51, 65, 85, 0.4); margin: 6px 0;">
                    <div style="margin-bottom: 8px;">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong>Konsentrasi: {ppm_input} PPM</strong> {ppm_status}
                        </div>
                        <div style="color: #94A3B8; font-size: 0.78rem; margin-top: 2px;">{ppm_sol}</div>
                    </div>
                    <hr style="border-color: rgba(51, 65, 85, 0.4); margin: 6px 0;">
                    <div>
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <strong>Suhu Air Tandon: {suhu_input}°C</strong> {suhu_status}
                        </div>
                        <div style="color: #94A3B8; font-size: 0.78rem; margin-top: 2px;">{suhu_sol}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    with tab_param:
        st.markdown("##### Standar Baku Parameter Nutrisi")
        p_pakcoy = PARAMETER_HIDROPONIK["Pakcoy"]
        p_selada = PARAMETER_HIDROPONIK["Selada"]

        data_komparasi = [
            {"Parameter": "Nama Ilmiah", "Pakcoy": p_pakcoy["nama_latin"], "Selada": p_selada["nama_latin"]},
            {"Parameter": "pH Ideal", "Pakcoy": p_pakcoy["ph_ideal"], "Selada": p_selada["ph_ideal"]},
            {"Parameter": "PPM Ideal", "Pakcoy": p_pakcoy["ppm_ideal"], "Selada": p_selada["ppm_ideal"]},
            {"Parameter": "EC Ideal (mS/cm)", "Pakcoy": p_pakcoy["ec_ideal"], "Selada": p_selada["ec_ideal"]},
            {"Parameter": "Suhu Air Tandon", "Pakcoy": p_pakcoy["suhu_air_ideal"], "Selada": p_selada["suhu_air_ideal"]},
            {"Parameter": "Suhu Lingkungan", "Pakcoy": p_pakcoy["suhu_lingkungan"], "Selada": p_selada["suhu_lingkungan"]},
            {"Parameter": "Masa Panen Rata-rata", "Pakcoy": p_pakcoy["waktu_panen"], "Selada": p_selada["waktu_panen"]},
        ]
        st.dataframe(pd.DataFrame(data_komparasi), use_container_width=True, hide_index=True)

    with tab_sop:
        st.markdown("##### Prosedur Standar Operasional (SOP) Sanitasi Instalasi")
        st.markdown(
            """
            <div style="background: rgba(15, 23, 42, 0.7); border: 1px solid rgba(51, 65, 85, 0.4); border-radius: 8px; padding: 16px; line-height: 1.55; color: #CBD5E1; font-size: 0.85rem;">
                <div style="color: #34D399; font-weight: 700; margin-bottom: 6px; font-size: 0.92rem;">
                    1. Protokol Kuras Tandon dan Sterilisasi Gully (Antar Siklus Panen)
                </div>
                <ol style="margin-top: 4px; padding-left: 20px;">
                    <li>Kuras seluruh larutan nutrisi sisa panen dan bersihkan endapan garam pupuk serta lumut.</li>
                    <li>Sikat talang gully dan wadah netpot menggunakan larutan pembersih netral.</li>
                    <li>Sirkulasikan air bersih yang dicampur <b>Hidrogen Peroksida (H2O2 3%)</b> dosis 10–15 mL per 10 Liter air selama 2–3 jam untuk mensterilkan pipa dan pompa.</li>
                    <li>Bilas sistem dengan air mengalir sebelum memulai pengisian air baku siklus tanam berikutnya.</li>
                </ol>
                <hr style="border-color: rgba(51, 65, 85, 0.4); margin: 10px 0;">
                <div style="color: #38BDF8; font-weight: 700; margin-bottom: 6px; font-size: 0.92rem;">
                    2. Protokol Pemeliharaan H2O2 Food Grade (Selama Masa Tanam Aktif)
                </div>
                <ul style="margin-top: 4px; padding-left: 20px;">
                    <li>Sebagai tindakan pencegahan jamur Pythium tanpa merusak perakaran: gunakan <b>H2O2 Food Grade 3%</b> dosis 1–2 mL per 10 Liter larutan nutrisi secara periodik pada malam hari.</li>
                    <li>H2O2 akan terurai menjadi molekul air murni (H2O) dan oksigen bebas (O2), meningkatkan oksigen terlarut sekaligus menekan inokulum spora patogen.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==============================================================================
# 10. HALAMAN 6: RIWAYAT PEMERIKSAAN
# ==============================================================================

elif menu_selection == "Riwayat Pemeriksaan":

    st.markdown(
        render_banner(
            "Riwayat Pemeriksaan Sistem",
            "Catatan log identifikasi dan evaluasi penyakit tanaman hidroponik selama sesi aktif aplikasi."
        ),
        unsafe_allow_html=True,
    )

    if not st.session_state.history:
        st.info("Belum ada catatan pemeriksaan pada sesi ini. Buka menu 'Diagnosis Penyakit' untuk memulai pemeriksaan.")
        st.button(
            "Buka Halaman Diagnosis",
            on_click=set_nav_page,
            args=("Diagnosis Penyakit",),
        )
    else:
        col_h_act1, col_h_act2 = st.columns([3, 1])
        with col_h_act1:
            st.success(f"Tercatat {len(st.session_state.history)} riwayat pemeriksaan dalam sesi aktif.")
        with col_h_act2:
            if st.button("Hapus Riwayat Sesi", use_container_width=True):
                st.session_state.history = []
                st.rerun()

        hist_records = []
        for h in st.session_state.history:
            hist_records.append({
                "Waktu": h["waktu"],
                "Komoditas": h["tanaman"],
                "Kode": h["prediksi"],
                "Nama Penyakit": h["nama_penyakit"],
                "Probabilitas": f"{h['top_probabilitas']:.2f}%",
                "Status Evaluasi": h["kesesuaian"],
                "Gejala Terpilih": ", ".join(h["gejala"])
            })

        df_hist = pd.DataFrame(hist_records)
        st.dataframe(df_hist, use_container_width=True, hide_index=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_exp1, col_exp2 = st.columns(2)
        with col_exp1:
            st.download_button(
                label="Unduh Riwayat (.csv)",
                data=df_hist.to_csv(index=False),
                file_name=f"Riwayat_HydroCare_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        with col_exp2:
            st.download_button(
                label="Unduh Riwayat (.json)",
                data=json.dumps(st.session_state.history, indent=2),
                file_name=f"Riwayat_HydroCare_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True
            )




