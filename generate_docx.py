"""
Skrip pembuat dokumen Microsoft Word (.docx) resmi dan komprehensif
untuk Dokumentasi & Penjelasan Sistem Pakar HydroCare.
"""

import os
from datetime import datetime
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    """Memberi warna latar belakang cell tabel."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Mengatur padding dalam cell tabel."""
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def create_styled_document():
    doc = docx.Document()

    # Konfigurasi Margin Halaman
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Warna Tema
    EMERALD = RGBColor(16, 185, 129)
    DARK_BLUE = RGBColor(15, 23, 42)
    GRAY = RGBColor(100, 116, 139)
    BLACK = RGBColor(30, 41, 59)

    # ==========================================================================
    # HALAMAN JUDUL / COVER HEADER
    # ==========================================================================
    if os.path.exists("assets/logo_clean.png"):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_after = Pt(12)
        run_logo = p_logo.add_run()
        run_logo.add_picture("assets/logo_clean.png", width=Inches(2.4))

    p_badge = doc.add_paragraph()
    p_badge.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_badge = p_badge.add_run("DOKUMENTASI SISTEM PAKAR AGRI-TEKNOLOGI")
    run_badge.font.name = "Arial"
    run_badge.font.size = Pt(10)
    run_badge.font.bold = True
    run_badge.font.color.rgb = EMERALD

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(8)
    run_title = p_title.add_run("HYDROCARE\nSistem Pakar Diagnosis Penyakit Tanaman Hidroponik")
    run_title.font.name = "Arial"
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = DARK_BLUE

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(20)
    run_sub = p_sub.add_run("Implementasi Metode Hibrida Forward Chaining & Bernoulli Naïve Bayes Berbasis Web Streamlit")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(12)
    run_sub.font.italic = True
    run_sub.font.color.rgb = GRAY

    # Metadata Box
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_info = [
        ("Komoditas Sasaran", "Pakcoy (Brassica rapa) & Selada (Lactuca sativa)"),
        ("Metode Inferensi", "Forward Chaining (Rule-Based) + Bernoulli Naïve Bayes (Probabilistik)"),
        ("Teknologi Antarmuka", "Python 3.12, Streamlit (Dark Mode Architecture), Plotly Engine"),
        ("Tanggal Rilis", datetime.now().strftime("%d %B %Y"))
    ]
    for idx, (label, val) in enumerate(meta_info):
        row = meta_table.rows[idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.text = label
        cell_lbl.paragraphs[0].runs[0].font.bold = True
        cell_lbl.paragraphs[0].runs[0].font.size = Pt(9.5)
        cell_lbl.paragraphs[0].runs[0].font.color.rgb = DARK_BLUE
        cell_val.text = val
        cell_val.paragraphs[0].runs[0].font.size = Pt(9.5)
        cell_val.paragraphs[0].runs[0].font.color.rgb = BLACK
        set_cell_background(cell_lbl, "F1F5F9")
        set_cell_background(cell_val, "F8FAFC")
        set_cell_margins(cell_lbl, 80, 80, 120, 120)
        set_cell_margins(cell_val, 80, 80, 120, 120)

    doc.add_paragraph().paragraph_format.space_after = Pt(18)

    # ==========================================================================
    # BAB 1: PENDAHULUAN & URGENSI
    # ==========================================================================
    h1 = doc.add_heading("1. PENDAHULUAN DAN LATAR BELAKANG", level=1)
    h1.runs[0].font.color.rgb = DARK_BLUE

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Budidaya tanaman secara hidroponik (seperti sistem NFT dan DFT) memiliki keunggulan efisiensi air dan "
        "produktivitas per satuan luas yang tinggi. Namun, karakteristik instalasi hidroponik yang menggunakan satu "
        "tandon larutan nutrisi tertutup untuk mengaliri ratusan netpot secara simultan menimbulkan risiko agronomis yang sangat kritis: "
        "apabila satu tanaman terinfeksi patogen tular-air (water-borne pathogen), inokulum dapat menyebar melalui aliran nutrisi "
        "ke seluruh populasi tanaman dalam waktu 24 hingga 48 jam."
    )

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Petani dan praktisi sering mengalami kesulitan dalam mengidentifikasi gejala penyakit pada fase awal, "
        "serta kerap keliru membedakan penyakit layu akibat jamur (Fusarium), bakteri (Ralstonia), busuk akar (Pythium), "
        "atau sekadar defisiensi hara. Keterlambatan dan kesalahan penanganan berisiko memicu gagal panen total."
    )

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "HydroCare dikembangkan sebagai Sistem Pakar (Decision Support System) yang menggabungkan kepastian logika aturan "
        "ahli (Forward Chaining) dengan fleksibilitas inferensi probabilitas data (Bernoulli Naïve Bayes) guna menghadirkan "
        "diagnosis yang presisi, transparan, dan dapat ditindaklanjuti secara teknis di lapangan."
    )

    # ==========================================================================
    # BAB 2: METODE INFERENSI HIBRIDA
    # ==========================================================================
    h1 = doc.add_heading("2. ARSITEKTUR METODE HIBRIDA (DUAL-ENGINE)", level=1)
    h1.runs[0].font.color.rgb = DARK_BLUE

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Kelemahan umum sistem pakar aturan murni adalah sifatnya yang kaku (brittle): jika ada satu gejala saja yang belum muncul "
        "pada tanaman, aturan tidak akan terpicu (tidak cocok) sehingga sistem gagal memberikan kesimpulan. Sebaliknya, "
        "model probabilitas murni sering dianggap 'black box' yang sulit ditelusuri logikanya. "
        "HydroCare memadukan kedua metode ini secara komplementer:"
    )

    # 2.1 Forward Chaining
    h2 = doc.add_heading("2.1. Forward Chaining (Inferensi Berbasis Aturan)", level=2)
    h2.runs[0].font.color.rgb = EMERALD
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Forward Chaining menggunakan penalaran maju dari fakta gejala yang diamati pengguna menuju kesimpulan. "
        "Aturan direpresentasikan dalam format produksi:\n"
        "IF (Gejala_1 AND Gejala_2 AND ... AND Gejala_n) THEN Penyakit_Target.\n"
        "Suatu aturan dinyatakan Terpenuhi (Fired) apabila seluruh premis gejala yang dipersyaratkan oleh aturan tersebut "
        "merupakan himpunan bagian (subset) dari gejala yang dialami tanaman."
    )

    # 2.2 Bernoulli Naive Bayes
    h2 = doc.add_heading("2.2. Bernoulli Naïve Bayes (Inferensi Probabilistik)", level=2)
    h2.runs[0].font.color.rgb = EMERALD
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Bernoulli Naïve Bayes memodelkan keberadaan setiap gejala sebagai variabel biner (1 = ada gejala, 0 = tidak ada). "
        "Probabilitas posterior dihitung menggunakan Teorema Bayes dengan Laplace Smoothing (alpha = 1.0) untuk mencegah "
        "probabilitas nol pada kombinasi baru:\n\n"
        "P(C_k | X) proportional to P(C_k) * Product [ P(x_i | C_k)^x_i * (1 - P(x_i | C_k))^(1 - x_i) ]\n\n"
        "Kelebihan utama metode ini adalah kemampuannya memberikan ranking kepastian klinis meskipun tanaman baru "
        "menunjukkan sebagian gejala dan aturan Forward Chaining belum terpenuhi seutuhnya."
    )

    # 2.3 Evaluasi Model & Akurasi
    h2 = doc.add_heading("2.3. Evaluasi Model pada Data Sintetis", level=2)
    h2.runs[0].font.color.rgb = EMERALD

    t_eval = doc.add_table(rows=3, cols=4)
    t_eval.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Tanaman", "Jumlah Kelas Penyakit", "Akurasi Model", "Keterangan Evaluasi"]
    for i, h in enumerate(headers):
        cell = t_eval.rows[0].cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        set_cell_background(cell, "0F172A")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_margins(cell, 80, 80, 100, 100)

    eval_data = [
        ("Pakcoy", "3 Penyakit", "94.44%", "Dataset sintetis pola Tarigan et al. (2022)"),
        ("Selada", "7 Penyakit", "83.33%", "Dataset sintetis pola Minfo Polgan (2024)")
    ]
    for row_idx, r in enumerate(eval_data):
        row = t_eval.rows[row_idx + 1]
        for c_idx, val in enumerate(r):
            cell = row.cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(9)
            set_cell_background(cell, "F8FAFC" if row_idx % 2 == 0 else "F1F5F9")
            set_cell_margins(cell, 70, 70, 100, 100)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # ==========================================================================
    # BAB 3: BASIS PENGETAHUAN LENGKAP
    # ==========================================================================
    h1 = doc.add_heading("3. BASIS PENGETAHUAN (KNOWLEDGE BASE)", level=1)
    h1.runs[0].font.color.rgb = DARK_BLUE

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Basis pengetahuan HydroCare dibangun berdasarkan integrasi literatur patologi tanaman hidroponik, "
        "mencakup 10 kelas penyakit, 27 gejala patologis terorganisir per organ, dan 8 aturan Forward Chaining utama."
    )

    # Tabel Penyakit
    h2 = doc.add_heading("3.1. Katalog 10 Penyakit Tanaman", level=2)
    h2.runs[0].font.color.rgb = EMERALD

    t_p = doc.add_table(rows=11, cols=4)
    t_p.alignment = WD_TABLE_ALIGNMENT.CENTER
    p_headers = ["Kode", "Tanaman", "Nama Penyakit & Patogen", "Sumber Literatur"]
    for i, h in enumerate(p_headers):
        cell = t_p.rows[0].cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        set_cell_background(cell, "1E293B")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_margins(cell, 80, 80, 100, 100)

    p_rows = [
        ("PK-P01", "Pakcoy", "Rebah Semai (Rhizoctonia solani / Pythium)", "Tarigan et al. (2022)"),
        ("PK-P02", "Pakcoy", "Busuk Daun (Rhizoctonia solani / Alternaria)", "Tarigan et al. (2022)"),
        ("PK-P03", "Pakcoy", "Akar Gada (Plasmodiophora brassicae)", "Tarigan et al. (2022)"),
        ("SL-P01", "Selada", "Busuk Lunak (Pectobacterium carotovorum)", "Minfo Polgan (2024)"),
        ("SL-P02", "Selada", "Busuk Batang (Sclerotinia sclerotiorum)", "Minfo Polgan (2024)"),
        ("SL-P03", "Selada", "Busuk Pangkal Daun (Rhizoctonia / Phytophthora)", "Minfo Polgan (2024)"),
        ("SL-P04", "Selada", "Mata Kodok (Cercospora longissima)", "Minfo Polgan (2024)"),
        ("SL-P05", "Selada", "Layu Fusarium (Fusarium oxysporum f. sp. lactucae)", "Minfo Polgan (2024)"),
        ("SL-P06", "Selada", "Busuk Akar (Pythium ultimum / Oomycota)", "Minfo Polgan (2024)"),
        ("SL-P07", "Selada", "Layu Bakteri (Ralstonia solanacearum)", "Minfo Polgan (2024)")
    ]
    for r_idx, r in enumerate(p_rows):
        row = t_p.rows[r_idx + 1]
        for c_idx, val in enumerate(r):
            cell = row.cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "FFFFFF" if r_idx % 2 == 0 else "F8FAFC")
            set_cell_margins(cell, 60, 60, 80, 80)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Tabel Aturan Forward Chaining
    h2 = doc.add_heading("3.2. Basis Aturan Forward Chaining (8 Aturan Aktif)", level=2)
    h2.runs[0].font.color.rgb = EMERALD

    t_r = doc.add_table(rows=9, cols=4)
    t_r.alignment = WD_TABLE_ALIGNMENT.CENTER
    r_headers = ["Kode Aturan", "Tanaman", "Premis Gejala yang Dibutuhkan", "Konklusi Penyakit"]
    for i, h in enumerate(r_headers):
        cell = t_r.rows[0].cells[i]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        set_cell_background(cell, "1E293B")
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_margins(cell, 80, 80, 100, 100)

    r_rows = [
        ("PK-R01", "Pakcoy", "PK-G03, PK-G04, PK-G05, PK-G06", "PK-P02 (Busuk Daun)"),
        ("SL-R01", "Selada", "SL-G01, SL-G02", "SL-P01 (Busuk Lunak)"),
        ("SL-R02", "Selada", "SL-G03, SL-G04", "SL-P02 (Busuk Batang)"),
        ("SL-R03", "Selada", "SL-G05, SL-G06, SL-G07", "SL-P03 (Busuk Pangkal Daun)"),
        ("SL-R04", "Selada", "SL-G07, SL-G09", "SL-P04 (Mata Kodok)"),
        ("SL-R05", "Selada", "SL-G06, SL-G11, SL-G12, SL-G13, SL-G14", "SL-P05 (Layu Fusarium)"),
        ("SL-R06", "Selada", "SL-G06, SL-G10, SL-G11, SL-G15, SL-G16, SL-G17", "SL-P06 (Busuk Akar Pythium)"),
        ("SL-R07", "Selada", "SL-G06, SL-G07, SL-G11, SL-G12, SL-G18", "SL-P07 (Layu Bakteri)")
    ]
    for r_idx, r in enumerate(r_rows):
        row = t_r.rows[r_idx + 1]
        for c_idx, val in enumerate(r):
            cell = row.cells[c_idx]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "FFFFFF" if r_idx % 2 == 0 else "F8FAFC")
            set_cell_margins(cell, 60, 60, 80, 80)

    # ==========================================================================
    # BAB 4: FITUR APLIKASI WEB & "SISTEM-ABLE"
    # ==========================================================================
    h1 = doc.add_heading("4. FITUR UTAMA & ARSITEKTUR WEB STREAMLIT", level=1)
    h1.runs[0].font.color.rgb = DARK_BLUE

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Aplikasi web HydroCare dibangun di atas framework Streamlit dengan kustomisasi CSS tingkat lanjut "
        "yang menghadirkan antarmuka Dark Mode elegan (#0B1120, aksen hijau zamrud #10B981) dan arsitektur 'Sistem-Able' "
        "(berkelanjutan dan siap guna). Terdapat 5 modul utama:"
    )

    modules = [
        ("• Modul Beranda (Landing Page):",
         "Menyajikan gambaran umum sistem pakar, statistik basis pengetahuan (Pakcoy 94.44%, Selada 83.33%, 8 aturan Forward Chaining, 27 gejala), "
         "alur kerja pemeriksaan 4 tahap, serta perbandingan keunggulan metode hibrida dengan tombol aksi langsung."),
        ("• Modul Diagnosis Penyakit (Core Engine):", 
         "Menyediakan seleksi komoditas (Pakcoy dan Selada), filter gejala terstruktur per organ tanaman (Daun, Batang & Pangkal, Akar, dll.), "
         "sampel skenario pengujian klinis, grafik batang distribusi probabilitas Naïve Bayes, "
         "penelusuran status kecocokan aturan Forward Chaining secara transparan, serta SOP penanganan teknis agroteknologi."),
        ("• Modul Metodologi & Basis Aturan:", 
         "Menjelaskan dasar matematis Teorema Bayes, mekanisme inferensi deduktif, serta tabel kinerja model pada dataset literatur."),
        ("• Modul Katalog Penyakit & Gejala:", 
         "Katalog interaktif lengkap 10 penyakit patologis, 27 gejala klinis, serta matriks 29 relasi gejala-penyakit."),
        ("• Modul Parameter Kualitas Larutan Nutrisi:", 
         "Kalkulator pengecekan kualitas larutan tandon (pH, PPM, dan suhu air) dengan peringatan otomatis jika suhu > 25°C "
         "(titik rawan jamur Pythium & bakteri busuk lunak), panduan dosis H2O2 Food Grade 3%, dan matriks standar hara Pakcoy vs Selada."),
        ("• Modul Riwayat Pemeriksaan:",
         "Pencatatan audit trail dari setiap pemeriksaan yang dilakukan selama sesi aktif, lengkap dengan opsi ekspor riwayat ke format CSV atau JSON.")
    ]
    for title, desc in modules:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        run_t = p.add_run(title + " ")
        run_t.bold = True
        run_t.font.color.rgb = DARK_BLUE
        p.add_run(desc)

    # ==========================================================================
    # BAB 5: PANDUAN RINGKAS PRESENTASI
    # ==========================================================================
    h1 = doc.add_heading("5. PANDUAN PRESENTASI PROFESIONAL (TO THE POINT)", level=1)
    h1.runs[0].font.color.rgb = DARK_BLUE

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.add_run(
        "Bagi pembawa presentasi, berikut poin narasi lugas dan profesional yang disarankan saat memaparkan HydroCare di hadapan penguji atau audiens:"
    )

    speech_points = [
        ("Masalah:", "Pada hidroponik, sirkulasi nutrisi tertutup menyebabkan satu tanaman sakit dapat menulari seluruh talang dalam 24–48 jam."),
        ("Solusi:", "HydroCare hadir sebagai sistem pakar pendukung keputusan untuk mendeteksi penyakit sedini mungkin."),
        ("Keunggulan Metode Hibrida:", "Forward Chaining memberikan kepastian aturan pakar saat gejala lengkap; Naïve Bayes memberikan estimasi probabilitas cerdas saat gejala baru sebagian, sehingga sistem tidak pernah buntu."),
        ("Nilai Tambah 'Sistem-Able':", "Tidak hanya memberi vonis penyakit, tapi menyediakan SOP penanganan darurat, kalkulator pencegahan kualitas air nutrisi, dan transparansi pohon aturan tanpa black-box.")
    ]
    for lbl, txt in speech_points:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        r_lbl = p.add_run(f"- {lbl} ")
        r_lbl.bold = True
        r_lbl.font.color.rgb = EMERALD
        p.add_run(txt)

    # Simpan file dokumen
    output_filename = "Penjelasan_Sistem_Pakar_HydroCare.docx"
    doc.save(output_filename)
    print(f"File dokumen berhasil dibuat: {output_filename}")

if __name__ == "__main__":
    create_styled_document()
