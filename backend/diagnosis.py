
from pathlib import Path
import warnings
import pandas as pd
import joblib

# Mencegah peringatan versi unpickle scikit-learn
try:
    from sklearn.exceptions import InconsistentVersionWarning
    warnings.filterwarnings("ignore", category=InconsistentVersionWarning)
except ImportError:
    warnings.filterwarnings("ignore")



# ==========================================
# 1. KONFIGURASI DIREKTORI
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"


# ==========================================
# 2. MEMUAT DATA
# ==========================================

data_penyakit = pd.read_csv(
    DATA_DIR / "data_penyakit.csv",
    encoding="utf-8-sig"
)

data_gejala = pd.read_csv(
    DATA_DIR / "data_gejala.csv",
    encoding="utf-8-sig"
)

data_aturan = pd.read_csv(
    DATA_DIR / "data_aturan.csv",
    encoding="utf-8-sig"
)

data_relasi = pd.read_csv(
    DATA_DIR / "data_relasi.csv",
    encoding="utf-8-sig"
)

# Membersihkan nama kolom dan nilai teks
for df in [data_penyakit, data_gejala, data_aturan, data_relasi]:
    df.columns = df.columns.str.replace(
        "\ufeff", "", regex=False
    ).str.strip()

    for kolom in df.select_dtypes(include="object").columns:
        df[kolom] = (
            df[kolom]
            .astype(str)
            .str.replace("\ufeff", "", regex=False)
            .str.strip()
        )


# ==========================================
# 3. MEMUAT MODEL NAIVE BAYES
# ==========================================

model_pakcoy = joblib.load(
    MODEL_DIR / "model_naive_bayes_pakcoy.pkl"
)

model_selada = joblib.load(
    MODEL_DIR / "model_naive_bayes_selada.pkl"
)


# ==========================================
# 4. MEMASTIKAN ATURAN PAKCOY TERSEDIA
# ==========================================

# Aturan PK-R01 sudah disusun pada basis pengetahuan.
# Bagian ini menjadi pengaman jika CSV yang digunakan
# belum memuat aturan Pakcoy tersebut.

if "PK-R01" not in data_aturan["kode_aturan"].values:

    aturan_pakcoy = pd.DataFrame([{
        "kode_aturan": "PK-R01",
        "tanaman": "Pakcoy",
        "gejala": "PK-G03, PK-G04, PK-G05, PK-G06",
        "kode_penyakit": "PK-P02"
    }])

    data_aturan = pd.concat(
        [aturan_pakcoy, data_aturan],
        ignore_index=True
    )


# ==========================================
# 5. FUNGSI DIAGNOSIS
# ==========================================

def diagnosis_hydrocare(tanaman, gejala_dipilih):

    # Memilih model berdasarkan tanaman
    if tanaman == "Pakcoy":
        model = model_pakcoy

    elif tanaman == "Selada":
        model = model_selada

    else:
        raise ValueError(
            "Tanaman harus Pakcoy atau Selada."
        )

    # Memvalidasi gejala
    gejala_valid = data_gejala[
        data_gejala["tanaman"] == tanaman
    ]["kode_gejala"].tolist()

    gejala_dipilih = set(gejala_dipilih)

    if not gejala_dipilih:
        raise ValueError(
            "Pilih minimal satu gejala."
        )

    gejala_tidak_valid = (
        gejala_dipilih - set(gejala_valid)
    )

    if gejala_tidak_valid:
        raise ValueError(
            f"Kode gejala tidak valid: {gejala_tidak_valid}"
        )

    # --------------------------------------
    # A. FORWARD CHAINING
    # --------------------------------------

    aturan_tanaman = data_aturan[
        data_aturan["tanaman"] == tanaman
    ]

    aturan_cocok = []

    for _, aturan in aturan_tanaman.iterrows():

        gejala_aturan = set(
            kode.strip()
            for kode in aturan["gejala"].split(",")
        )

        if gejala_aturan.issubset(gejala_dipilih):

            aturan_cocok.append({
                "kode_aturan": aturan["kode_aturan"],
                "kode_penyakit": aturan["kode_penyakit"]
            })

    # --------------------------------------
    # B. NAIVE BAYES
    # --------------------------------------

    fitur = list(model.feature_names_in_)

    input_gejala = pd.DataFrame(
        [[
            1 if kode in gejala_dipilih else 0
            for kode in fitur
        ]],
        columns=fitur
    )

    prediksi = str(model.predict(input_gejala)[0])

    probabilitas = model.predict_proba(
        input_gejala
    )[0]

    hasil_probabilitas = pd.DataFrame({
        "kode_penyakit": model.classes_,
        "probabilitas": probabilitas * 100
    })

    hasil_probabilitas = (
        hasil_probabilitas
        .sort_values(
            "probabilitas",
            ascending=False
        )
        .reset_index(drop=True)
    )

    # --------------------------------------
    # C. INFORMASI PENYAKIT
    # --------------------------------------

    info_penyakit = data_penyakit[
        data_penyakit["kode_penyakit"] == prediksi
    ]

    if info_penyakit.empty:
        nama_penyakit = "Tidak diketahui"
    else:
        nama_penyakit = info_penyakit.iloc[0][
            "nama_penyakit"
        ]

    # --------------------------------------
    # D. PERBANDINGAN HASIL METODE
    # --------------------------------------

    penyakit_fc = [
        aturan["kode_penyakit"]
        for aturan in aturan_cocok
    ]

    if not penyakit_fc:

        kesesuaian = (
            "Tidak ada aturan Forward Chaining yang cocok."
        )

    elif prediksi in penyakit_fc:

        kesesuaian = (
            "Hasil Forward Chaining dan Naive Bayes konsisten."
        )

    else:

        kesesuaian = (
            "Hasil kedua metode berbeda."
        )

    # --------------------------------------
    # E. HASIL AKHIR
    # --------------------------------------

    return {
        "tanaman": tanaman,
        "prediksi": prediksi,
        "nama_penyakit": nama_penyakit,
        "probabilitas": hasil_probabilitas,
        "aturan_cocok": aturan_cocok,
        "kesesuaian": kesesuaian
    }


# ==========================================
# 6. FUNGSI MENGAMBIL DAFTAR GEJALA
# ==========================================

def get_gejala(tanaman):

    if tanaman not in ["Pakcoy", "Selada"]:
        raise ValueError(
            "Tanaman harus Pakcoy atau Selada."
        )

    hasil = data_gejala[
        data_gejala["tanaman"] == tanaman
    ]

    return hasil.reset_index(drop=True)


# ==========================================
# 7. FUNGSI MENGAMBIL INFORMASI PENYAKIT
# ==========================================

def get_penyakit(tanaman):

    if tanaman not in ["Pakcoy", "Selada"]:
        raise ValueError(
            "Tanaman harus Pakcoy atau Selada."
        )

    hasil = data_penyakit[
        data_penyakit["tanaman"] == tanaman
    ]

    return hasil.reset_index(drop=True)
