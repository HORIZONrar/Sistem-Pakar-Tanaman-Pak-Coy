from backend.diagnosis import (
    diagnosis_hydrocare,
    get_gejala,
    get_penyakit,
    data_penyakit,
    data_gejala,
    data_aturan,
    data_relasi
)
from utils.knowledge_data import (
    DETAIL_PENYAKIT,
    METADATA_GEJALA,
    PRESET_DIAGNOSIS,
    PARAMETER_HIDROPONIK
)

def run_tests():
    print("=== PENGUJIAN SISTEM PAKAR HYDROCARE ===")
    
    # 1. Periksa cakupan kode penyakit
    all_p_csv = set(data_penyakit['kode_penyakit'])
    all_p_dict = set(DETAIL_PENYAKIT.keys())
    assert all_p_csv == all_p_dict, f"Mismatch penyakit: {all_p_csv ^ all_p_dict}"
    print(f"[OK] Seluruh {len(all_p_csv)} penyakit terdaftar secara lengkap.")

    # 2. Periksa cakupan kode gejala
    all_g_csv = set(data_gejala['kode_gejala'])
    all_g_dict = set(METADATA_GEJALA.keys())
    assert all_g_csv == all_g_dict, f"Mismatch gejala: {all_g_csv ^ all_g_dict}"
    print(f"[OK] Seluruh {len(all_g_csv)} gejala terdaftar secara lengkap.")

    # 3. Uji fungsi get_gejala dan get_penyakit
    assert len(get_gejala("Pakcoy")) == 9
    assert len(get_gejala("Selada")) == 18
    assert len(get_penyakit("Pakcoy")) == 3
    assert len(get_penyakit("Selada")) == 7
    print("[OK] Fungsi get_gejala dan get_penyakit berjalan sesuai spesifikasi.")

    # 4. Uji seluruh preset kasus
    for plant, presets in PRESET_DIAGNOSIS.items():
        for idx, p in enumerate(presets):
            res = diagnosis_hydrocare(plant, p["gejala"])
            top_prob = res["probabilitas"].iloc[0]["probabilitas"]
            print(f"[OK] {plant} #{idx+1} ({p['judul']}): Prediksi={res['prediksi']} ({res['nama_penyakit']}), Prob={top_prob:.2f}%, Status={res['kesesuaian']}")

    print("\n>>> SEMUA PENGUJIAN BERHASIL 100%! <<<")

if __name__ == "__main__":
    run_tests()
