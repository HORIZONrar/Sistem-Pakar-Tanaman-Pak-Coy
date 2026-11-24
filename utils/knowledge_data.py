"""
HydroCare - Knowledge Base & Enrichment Data
Modul ini menyediakan informasi patologi mendalam, solusi teknis hidroponik,
kategorisasi gejala berdasarkan organ, preset diagnosis, serta panduan nutrisi.
"""

# ==============================================================================
# 1. ENSIKLOPEDIA & SOLUSI PENYAKIT HIDROPONIK
# ==============================================================================

DETAIL_PENYAKIT = {
    "PK-P01": {
        "nama": "Rebah Semai (Damping-off)",
        "tanaman": "Pakcoy",
        "nama_latin": "Rhizoctonia solani / Pythium spp.",
        "tipe_patogen": "Jamur / Oomycota Patogen Tular-Air",
        "deskripsi": (
            "Penyakit rebah semai menyerang benih dan bibit pakcoy pada fase pembibitan "
            "(nursery). Jaringan pangkal batang mengalami pembusukan basah berwarna cokelat "
            "gelap sehingga bibit roboh, terkulai, dan mati secara massal dalam wadah semai."
        ),
        "faktor_pemicu": [
            "Media semai (rockwool) terlalu basah / jenuh air tanpa aerasi cukup",
            "Kelembaban ruang semai terlalu tinggi (RH > 85%)",
            "Sirkulasi udara buruk di area pembibitan",
            "Suhu larutan/lingkungan hangat lembab (26–30°C)"
        ],
        "tindakan_darurat": [
            "Segera pisahkan dan musnahkan bibit yang roboh beserta media rockwool-nya.",
            "Sterilkan baki semai (tray) dengan larutan klorin 5% atau alkohol 70%.",
            "Keringkan media semai yang tersisa, kurangi frekuensi pemberian air/nutrisi."
        ],
        "solusi_hidroponik": [
            "Perbaiki sirkulasi udara dengan memasang mini fan di rak pembibitan.",
            "Berikan pencahayaan memadai (minimal 12–14 jam per hari) agar bibit tidak etiolasi.",
            "Jaga kelembaban rockwool tetap lembab kapas, bukan tergenang air.",
            "Aplikasi agen hayati Trichoderma harzianum pada media semai sebelum sebar benih."
        ],
        "pencegahan_berkelanjutan": (
            "Gunakan benih bersertifikat bebas patogen, jaga sanitasi alat potong rockwool, "
            "dan pastikan baki semai selalu didesinfeksi sebelum siklus tanam baru."
        ),
        "sumber": "Tarigan et al. (2022)"
    },
    "PK-P02": {
        "nama": "Busuk Daun (Leaf Rot / Blight)",
        "tanaman": "Pakcoy",
        "nama_latin": "Rhizoctonia solani / Alternaria brassicae",
        "tipe_patogen": "Jamur Patogen Daun & Batang",
        "deskripsi": (
            "Penyakit busuk daun menyebabkan bercak basah cokelat kehitaman pada helai daun "
            "dan tangkai pakcoy. Pada suhu tinggi, bercak membesar dan berubah menjadi krem "
            "atau kecokelatan pucat. Jika tidak ditangani, daun membusuk basah dan tanaman layu."
        ),
        "faktor_pemicu": [
            "Percikan air nutrisi mengenai permukaan daun bawah",
            "Jarak tanam terlalu rapat sehingga kanopi daun saling menumpuk",
            "Kelembaban udara greenhouse tinggi dengan aliran udara stagnan",
            "Suhu lingkungan tinggi disertai embun daun berkepanjangan"
        ],
        "tindakan_darurat": [
            "Pangkas daun yang berbercak menggunakan gunting steril dan buang dari area hidroponik.",
            "Hindari menyemprot tanaman dengan air atau pupuk daun saat siang/sore hari.",
            "Koreksi aliran gully agar aliran nutrisi tenang tanpa percikan ke daun."
        ],
        "solusi_hidroponik": [
            "Atur jarak antar lubang netpot minimal 15–20 cm untuk varietas Pakcoy.",
            "Tingkatkan ventilasi greenhouse dengan mengaktifkan exhaust fan atau kipas sirkulasi.",
            "Gunakan biofungisida berbasis Bacillus subtilis atau Trichoderma spp.",
            "Jaga kebersihan talang hidroponik dari daun gugur yang membusuk di saluran."
        ],
        "pencegahan_berkelanjutan": (
            "Rutin melakukan sanitasi instalasi talang NFT/DFT, mengontrol kepadatan tanaman, "
            "serta menjaga RH greenhouse di bawah 70%."
        ),
        "sumber": "Tarigan et al. (2022)"
    },
    "PK-P03": {
        "nama": "Akar Gada (Clubroot)",
        "tanaman": "Pakcoy",
        "nama_latin": "Plasmodiophora brassicae",
        "tipe_patogen": "Protista Obligat Parasitik Akar (Brassicaceae)",
        "deskripsi": (
            "Akar gada menyebabkan sel-sel akar mengalami hipertrofi dan hiperplasia, "
            "membentuk benjolan atau pembengkakan seperti gada. Jaringan pengangkut tersumbat, "
            "menyebabkan tanaman kerdil, daun menguning, dan layu saat siang terik matahari."
        ),
        "faktor_pemicu": [
            "pH larutan nutrisi asam (di bawah 6.0)",
            "Kontaminasi spora istirahat (resting spores) dari sumber air atau media terkontaminasi",
            "Suhu nutrisi hangat (22–26°C)",
            "Ketiadaan filtrasi air baku hidroponik"
        ],
        "tindakan_darurat": [
            "Cabut dan hancurkan tanaman yang akarnya membengkak (jangan buang di dekat greenhouse).",
            "Kuras total tandon nutrisi dan pipa instalasi.",
            "Lakukan desinfeksi sistem secara menyeluruh dengan larutan hidrogen peroksida (H2O2) atau klorin."
        ],
        "solusi_hidroponik": [
            "Sesuaikan pH larutan nutrisi pada kisaran 6.5–7.0 (kondisi netral menekan germinasi spora).",
            "Gunakan air baku yang telah melalui filter sedimen dan sterilisasi UV.",
            "Pastikan netpot dan pipa dibersihkan dengan sabun dan disinfektan sebelum tanam ulang.",
            "Rotasi tanaman pada instalasi dengan tanaman non-Brassicaceae (seperti selada atau seledri)."
        ],
        "pencegahan_berkelanjutan": (
            "Gunakan air baku berkualitas, hindari media tanah mendekati area hidroponik, "
            "dan sterilisasi sistem secara berkala."
        ),
        "sumber": "Tarigan et al. (2022)"
    },
    "SL-P01": {
        "nama": "Busuk Lunak (Bacterial Soft Rot)",
        "tanaman": "Selada",
        "nama_latin": "Pectobacterium carotovorum (Erwinia)",
        "tipe_patogen": "Bakteri Gram Negatif Pektinolitik",
        "deskripsi": (
            "Penyakit busuk lunak menyerang pangkal daun dan batang selada. Bakteri memproduksi "
            "enzim pektolitik yang melarutkan dinding sel tanaman, menyebabkan jaringan melunak, "
            "berair, berubah cokelat kotor, dan cepat membusuk disertai bau tidak sedap."
        ),
        "faktor_pemicu": [
            "Suhu air tandon nutrisi tinggi (> 26°C)",
            "Luka mekanis pada daun atau pangkal batang saat transplanting",
            "Percikan larutan nutrisi mengenai daun selada yang rapuh",
            "Kondisi talang kotor dengan akumulasi sisa organik"
        ],
        "tindakan_darurat": [
            "Segera cabut tanaman yang terinfeksi sebelum bakteri menyebar melalui aliran nutrisi bersama.",
            "Kuras tandon nutrisi dan ganti larutan nutrisi secara total.",
            "Bilas gully/pipa dengan larutan sanitasi hidrogen peroksida food grade 3%."
        ],
        "solusi_hidroponik": [
            "Turunkan suhu tandon nutrisi (jaga di bawah 24°C, ideal 19–22°C) menggunakan chiller atau peneduh tandon.",
            "Berhati-hatilah saat menanam bibit agar tidak menimbulkan luka pada batang.",
            "Tingkatkan aerasi tandon nutrisi dengan aerator mikro (DO > 6 ppm).",
            "Hindari pemberian nitrogen berlebih yang membuat jaringan tanaman terlalu lunak."
        ],
        "pencegahan_berkelanjutan": (
            "Sanitasi ketat, kontrol suhu larutan nutrisi harian, dan pertahankan tingkat kebersihan sistem hidroponik."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P02": {
        "nama": "Busuk Batang (Stem Rot)",
        "tanaman": "Selada",
        "nama_latin": "Sclerotinia sclerotiorum / Bakteri Patogen",
        "tipe_patogen": "Jamur / Bakteri Patogen Batang",
        "deskripsi": (
            "Busuk batang ditandai dengan batang daun selada yang melunak, menguning, dan "
            "mengeluarkan cairan berlendir. Tanaman kehilangan penopang struktural dan terkulai "
            "ke permukaan styrofoam atau netpot."
        ),
        "faktor_pemicu": [
            "Pangkal batang tanaman terendam nutrisi secara permanen",
            "Kelembaban kanopi sangat tinggi akibat sirkulasi udara macet",
            "Endapan lumut dan garam pupuk di bibir netpot yang mengiritasi batang"
        ],
        "tindakan_darurat": [
            "Angkat tanaman yang sakit, bersihkan netpot dari lumut dan sisa jaringan busuk.",
            "Turunkan ketinggian genangan air pada sistem DFT agar pangkal batang memiliki ruang bernapas.",
            "Keringkan area leher akar tanaman."
        ],
        "solusi_hidroponik": [
            "Pastikan posisi netpot tidak menenggelamkan leher batang; hanya akar yang boleh menyentuh air nutrisi.",
            "Gunakan netpot beraerasi baik dengan lubang samping yang cukup.",
            "Semprotkan biobakterisida/biofungisida hayati (Bacillus subtilis / Pseudomonas fluorescens).",
            "Jaga sirkulasi udara aktif dengan kipas kanopi."
        ],
        "pencegahan_berkelanjutan": (
            "Gunakan ukuran netpot yang sesuai, kendalikan tinggi aliran nutrisi film pada sistem NFT (ketebalan 2–4 mm)."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P03": {
        "nama": "Busuk Pangkal Daun (Basal Rot)",
        "tanaman": "Selada",
        "nama_latin": "Rhizoctonia solani / Phytophthora cryptogea",
        "tipe_patogen": "Jamur Patogen Tular-Nutrisi",
        "deskripsi": (
            "Penyakit ini menyerang pelepah pangkal daun selada yang bersentuhan dengan media "
            "atau aliran larutan. Ujung dan pelepah daun mencokelat, membusuk basah, dan menyebabkan "
            "daun luar menguning lalu rontok berurutan dari bawah ke atas."
        ),
        "faktor_pemicu": [
            "Air nutrisi menyentuh pangkal daun secara berlebihan",
            "Kepadatan tanaman terlalu tinggi, daun bawah kekurangan cahaya",
            "Kadar oksigen terlarut (Dissolved Oxygen) pada nutrisi rendah"
        ],
        "tindakan_darurat": [
            "Pangkas helai-helai daun terbawah yang membusuk.",
            "Kurangi debit aliran nutrisi jika air meluap membasahi pangkal daun.",
            "Semprotkan larutan fungisida nabati atau tembaga dosis rendah pada pangkal tanaman."
        ],
        "solusi_hidroponik": [
            "Pastikan jarak antara lubang tanam selada minimal 18–22 cm.",
            "Tambahkan aerator gelembung mikro di tandon untuk meningkatkan DO.",
            "Rutin buang daun tua kuning di bagian pangkal sebelum membusuk di instalasi.",
            "Periksa EC larutan agar tidak terjadi stres osmotik (jaga 1.2–1.6 mS/cm)."
        ],
        "pencegahan_berkelanjutan": (
            "Jaga kekeringan pangkal daun bagian atas dan lakukan pemangkasan daun bawah yang menua secara rutin."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P04": {
        "nama": "Mata Kodok / Bercak Daun Cercospora (Frog-eye Leaf Spot)",
        "tanaman": "Selada",
        "nama_latin": "Cercospora longissima",
        "tipe_patogen": "Jamur Ascomycota",
        "deskripsi": (
            "Penyakit bercak daun mata kodok menimbulkan bercak bulat khas berwarna cokelat kehitaman "
            "dengan bagian tengah berwarna abu-abu keputihan mirip mata kodok. Daun di sekitar bercak "
            "menguning klorosis dan kualitas selada menurun drastis."
        ),
        "faktor_pemicu": [
            "Kelembaban relatif sangat tinggi di malam hari (> 90%)",
            "Adanya tetesan air kondensasi atap greenhouse menimpa daun",
            "Kurangnya penyinaran matahari pagi",
            "Suhu lingkungan 25–30°C"
        ],
        "tindakan_darurat": [
            "Petik dan musnahkan daun yang memiliki bercak mata kodok sedini mungkin.",
            "Hentikan sementara pengabutan (misting) atau penyemprotan pupuk daun.",
            "Tingkatkan ventilasi greenhouse untuk menurunkan kelembaban."
        ],
        "solusi_hidroponik": [
            "Cegah tetesan kondensasi atap plastik UV mengenai tanaman dengan sirkulasi udara aktif.",
            "Semprot biofungisida Trichoderma atau ekstrak mimba secara berkala tiap 7 hari.",
            "Pastikan tanaman mendapatkan cahaya matahari optimal untuk mengeringkan embun daun pagi.",
            "Jaga nutrisi kalium (K) dan kalsium (Ca) seimbang untuk mempertebal dinding sel daun."
        ],
        "pencegahan_berkelanjutan": (
            "Atur ventilasi greenhouse, pasang exhaust fan, dan jaga kanopi daun tetap kering."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P05": {
        "nama": "Layu Fusarium (Fusarium Wilt)",
        "tanaman": "Selada",
        "nama_latin": "Fusarium oxysporum f. sp. lactucae",
        "tipe_patogen": "Jamur Vaskular Tular-Air & Benih",
        "deskripsi": (
            "Layu Fusarium menginfeksi pembuluh vaskular xilem selada. Tanaman mengalami layu bertahap, "
            "daun menguning kusam, tanaman berbau khas langu tapi jaringan yang terserang TIDAK BERLENDIR. "
            "Jika batang dipotong dan dicelupkan ke air bening, warna air tetap jernih (tanpa eksudat bakteri)."
        ),
        "faktor_pemicu": [
            "Suhu larutan nutrisi melonjak di atas 27–30°C pada siang hari",
            "Stres perakaran akibat kadar garam nutrisi (EC) terlalu tinggi",
            "Patogen terbawa benih atau air tandon yang tidak disterilkan",
            "Varietas selada yang tidak toleran Fusarium"
        ],
        "tindakan_darurat": [
            "Cabut seluruh tanaman yang menunjukkan gejala layu vaskular dan musnahkan.",
            "Kuras larutan tandon nutrisi secara total dan lakukan flushing instalasi dengan H2O2 3%.",
            "Dinginkan suhu air tandon secara konsisten."
        ],
        "solusi_hidroponik": [
            "Jaga suhu tandon nutrisi tetap dingin (< 23°C) dengan merendam botol es, atap pelindung, atau chiller.",
            "Inokulasi mikoriza atau Trichoderma harzianum sejak fase bibit untuk memblokade xilem dari Fusarium.",
            "Gunakan varietas selada tahan Fusarium (seperti varietas berlabel Fol: 1, 2, 3).",
            "Pasang sistem sterilisasi UV pada jalur sirkulasi tandon nutrisi."
        ],
        "pencegahan_berkelanjutan": (
            "Gunakan benih bersertifikat toleran, kontrol suhu larutan harian, dan sterilisasi total instalasi antar musim."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P06": {
        "nama": "Busuk Akar (Pythium Root Rot / Brown Root)",
        "tanaman": "Selada",
        "nama_latin": "Pythium ultimum / Pythium spp.",
        "tipe_patogen": "Oomycota Tular-Air ('Kanker Air Hidroponik')",
        "deskripsi": (
            "Busuk akar Pythium adalah momok paling merusak dalam hidroponik. Jamur menyerang sistem perakaran, "
            "membuat akar berwarna cokelat lumpur dan rapuh. Ketika akar dicabut, korteks luar terkelupas dan "
            "rambut akar tertinggal. Ditemukan miselium/hifa jamur, tanaman kurang kokoh, layu, dan akhirnya mati."
        ),
        "faktor_pemicu": [
            "Kadar oksigen terlarut (Dissolved Oxygen) rendah (< 4–5 mg/L)",
            "Suhu air nutrisi hangat (> 24–28°C)",
            "Aliran nutrisi terlalu lambat atau ada titik air mati (dead spots) di talang",
            "Akumulasi kotoran organik dan garam pupuk di dasar tandon"
        ],
        "tindakan_darurat": [
            "Pangkas akar yang berwarna cokelat gelap busuk hingga tersisa akar putih bersih.",
            "Tambahkan aerator berdaya tinggi (injektor venturi atau batu aerasi ekstra) ke tandon.",
            "Kuras dan bersihkan tandon, tambahkan larutan H2O2 food grade dosis aman (1–2 mL per 10 L air nutrisi)."
        ],
        "solusi_hidroponik": [
            "Pastikan kadar DO tandon selalu di atas 6–8 mg/L.",
            "Jaga suhu nutrisi tetap sejuk di rentang 18–22°C.",
            "Bersihkan endapan tandon dan pipa gully setiap 2 minggu sekali.",
            "Gunakan agen hayati Bacillus amyloliquefaciens atau Streptomyces lydicus untuk menekan Pythium."
        ],
        "pencegahan_berkelanjutan": (
            "Aerasi super jenuh, pendinginan tandon nutrisi, dan flushing teratur adalah kunci bebas Pythium."
        ),
        "sumber": "Minfo Polgan (2024)"
    },
    "SL-P07": {
        "nama": "Layu Bakteri (Bacterial Wilt)",
        "tanaman": "Selada",
        "nama_latin": "Ralstonia solanacearum / Xanthomonas spp.",
        "tipe_patogen": "Bakteri Vaskular Sistemik",
        "deskripsi": (
            "Layu bakteri menyebabkan tanaman selada layu mendadak saat siang hari dan daun menguning. "
            "Tanaman dapat tiba-tiba mati dalam 24–48 jam. Ciri pembeda utama: jika pangkal batang dipotong "
            "dan dicelupkan ke dalam gelas air bening, akan keluar aliran cairan putih susu (bacterial ooze stream) "
            "yang merupakan jutaan sel bakteri aktif."
        ),
        "faktor_pemicu": [
            "Suhu lingkungan dan air nutrisi tinggi (28–35°C)",
            "Bakteri menular melalui aliran air resirkulasi yang menghubungkan seluruh talang",
            "Penggunaan air baku dari sumur terbuka atau kolam tanpa filtrasi",
            "Luka pada perakaran saat pemindahan bibit"
        ],
        "tindakan_darurat": [
            "Segera cabut tanaman yang layu beserta tanaman di sebelah hilirnya dalam gully.",
            "Matikan sirkulasi ke gully terdampak untuk mencegah bakteri mengontaminasi seluruh tandon.",
            "Buang larutan nutrisi secara bertanggung jawab dan sterilkan instalasi dengan klorin/H2O2."
        ],
        "solusi_hidroponik": [
            "Gunakan lampu UV-C inline sterilizer pada pipa sirkulasi nutrisi.",
            "Sterilkan air baku hidroponik menggunakan filter karbon dan sediment 0.5 mikron.",
            "Jaga suhu tandon nutrisi tetap dingin untuk menghambat laju proliferasi bakteri.",
            "Terapkan biosurvei mandiri dengan uji celup batang berkala jika ada tanaman layu mencurigakan."
        ],
        "pencegahan_berkelanjutan": (
            "Desinfeksi total tandon dan instalasi pipa antar siklus panen, pastikan air baku steril bebas bakteri."
        ),
        "sumber": "Minfo Polgan (2024)"
    }
}

# ==============================================================================
# 2. METADATA & PENGELOMPOKAN GEJALA BERDASARKAN ORGAN
# ==============================================================================

METADATA_GEJALA = {
    # --- PAKCOY ---
    "PK-G01": {
        "organ": "Batang",
        "deskripsi": "Pembusukan pada jaringan batang, basah dan lunak",
        "icon": "🌱"
    },
    "PK-G02": {
        "organ": "Batang",
        "deskripsi": "Batang mengalami perubahan warna menjadi cokelat gelap dan membusuk",
        "icon": "🟫"
    },
    "PK-G03": {
        "organ": "Kondisi Umum",
        "deskripsi": "Tanaman tampak terkulai lemas, kehilangan turgor sel, dan layu",
        "icon": "🥀"
    },
    "PK-G04": {
        "organ": "Daun",
        "deskripsi": "Muncul bercak basah berair (water-soaked) berwarna cokelat kehitaman di helai daun",
        "icon": "🍃"
    },
    "PK-G05": {
        "organ": "Daun",
        "deskripsi": "Bercak hitam pada daun semakin membesar, meluas ke tulang daun",
        "icon": "🍂"
    },
    "PK-G06": {
        "organ": "Daun",
        "deskripsi": "Pada kondisi suhu tinggi/terik, bercak berubah warna menjadi krem keputihan atau kecokelatan pucat",
        "icon": "☀️"
    },
    "PK-G07": {
        "organ": "Akar",
        "deskripsi": "Terjadi pembengkakan abnormal, benjolan, atau bentuk gada pada sistem perakaran",
        "icon": "🥕"
    },
    "PK-G08": {
        "organ": "Kondisi Umum",
        "deskripsi": "Tanaman layu saat siang terik seolah kekurangan air meskipun nutrisi mengalir",
        "icon": "💧"
    },
    "PK-G09": {
        "organ": "Pertumbuhan",
        "deskripsi": "Pertumbuhan tanaman terhambat, kerdil, ukuran daun jauh di bawah standar",
        "icon": "📉"
    },

    # --- SELADA ---
    "SL-G01": {
        "organ": "Daun",
        "deskripsi": "Daun berubah warna menjadi cokelat dan akhirnya layu mengering",
        "icon": "🍂"
    },
    "SL-G02": {
        "organ": "Batang & Pangkal",
        "deskripsi": "Pangkal daun yang bersinggungan dengan batang membusuk basah",
        "icon": "🥀"
    },
    "SL-G03": {
        "organ": "Daun",
        "deskripsi": "Helai daun menguning disertai cairan lendir pekat",
        "icon": "🟡"
    },
    "SL-G04": {
        "organ": "Batang & Tangkai",
        "deskripsi": "Batang daun terasa lunak lembek saat dipegang dan berlendir",
        "icon": "💧"
    },
    "SL-G05": {
        "organ": "Daun & Pangkal",
        "deskripsi": "Ujung daun kecokelatan mengering dan pangkal daun mengalami pembusukan basah",
        "icon": "🍂"
    },
    "SL-G06": {
        "organ": "Daun",
        "deskripsi": "Daun-daun selada tampak lemas layu dan terkulai ke netpot",
        "icon": "🍃"
    },
    "SL-G07": {
        "organ": "Daun",
        "deskripsi": "Daun mengalami klorosis atau menguning secara menyeluruh atau bertahap",
        "icon": "🟡"
    },
    "SL-G08": {
        "organ": "Batang",
        "deskripsi": "Batang selada mengeluarkan eksudat atau lendir",
        "icon": "🧪"
    },
    "SL-G09": {
        "organ": "Daun",
        "deskripsi": "Bercak bulat cokelat kehitaman di permukaan atas daun (seperti mata kodok)",
        "icon": "👁️"
    },
    "SL-G10": {
        "organ": "Kondisi Umum",
        "deskripsi": "Tanaman kurang kokoh, mudah goyang atau roboh di dalam netpot",
        "icon": "⚠️"
    },
    "SL-G11": {
        "organ": "Karakteristik Fisik",
        "deskripsi": "Tanaman mengeluarkan bau busuk atau aroma langu tidak sedap",
        "icon": "👃"
    },
    "SL-G12": {
        "organ": "Kondisi Umum",
        "deskripsi": "Tanaman mendadak mati cepat dalam hitungan hari",
        "icon": "☠️"
    },
    "SL-G13": {
        "organ": "Karakteristik Fisik",
        "deskripsi": "Bagian tanaman yang terserang kering/layu tanpa lendir sama sekali (indikator non-lendir)",
        "icon": "🌵"
    },
    "SL-G14": {
        "organ": "Uji Celup Batang",
        "deskripsi": "Batang dipotong dan dicelupkan ke air bening, warna air tetap jernih tanpa cairan susu (Uji Fusarium Negatif Bakteri)",
        "icon": "🧪"
    },
    "SL-G15": {
        "organ": "Penampakan Khusus",
        "deskripsi": "Terdapat bagian tanaman atau miselium berwarna putih keputihan",
        "icon": "⚪"
    },
    "SL-G16": {
        "organ": "Akar",
        "deskripsi": "Korteks akar rapuh dan rambut akar tertinggal ketika akar diangkat/dicabut",
        "icon": "🌾"
    },
    "SL-G17": {
        "organ": "Akar & Tanda Jamur",
        "deskripsi": "Terlihat benang-benang hifa jamur putih keabuan menempel di perakaran",
        "icon": "🕸️"
    },
    "SL-G18": {
        "organ": "Uji Aliran Bakteri",
        "deskripsi": "Batang dipotong dan dicelupkan ke air bening, keluar aliran kabut cairan putih susu (Bacterial Ooze Test Positif)",
        "icon": "🥛"
    }
}

# ==============================================================================
# 3. PRESET DIAGNOSIS UNTUK PENGUJIAN KLINIS
# ==============================================================================

PRESET_DIAGNOSIS = {
    "Pakcoy": [
        {
            "judul": "Kasus Uji 1: Busuk Daun (Aturan PK-R01)",
            "gejala": ["PK-G03", "PK-G04", "PK-G05", "PK-G06"],
            "target": "PK-P02 (Busuk Daun)",
            "keterangan": "Pengujian pemenuhan aturan PK-R01 dengan estimasi probabilitas Naïve Bayes."
        },
        {
            "judul": "Kasus Uji 2: Indikasi Rebah Semai",
            "gejala": ["PK-G01", "PK-G02", "PK-G03"],
            "target": "PK-P01 (Rebah Semai)",
            "keterangan": "Pengujian kombinasi gejala pembusukan batang pada fase semai."
        },
        {
            "judul": "Kasus Uji 3: Indikasi Akar Gada",
            "gejala": ["PK-G07", "PK-G08", "PK-G09"],
            "target": "PK-P03 (Akar Gada)",
            "keterangan": "Pengujian gejala pembengkakan akar dan tanaman kerdil."
        }
    ],
    "Selada": [
        {
            "judul": "Kasus Uji 1: Busuk Lunak (Aturan SL-R01)",
            "gejala": ["SL-G01", "SL-G02"],
            "target": "SL-P01 (Busuk Lunak)",
            "keterangan": "Pengujian pemenuhan aturan SL-R01 pada pembusukan pangkal daun."
        },
        {
            "judul": "Kasus Uji 2: Bercak Daun Cercospora (Aturan SL-R04)",
            "gejala": ["SL-G07", "SL-G09"],
            "target": "SL-P04 (Mata Kodok)",
            "keterangan": "Pengujian pemenuhan aturan SL-R04 pada klorosis dan bercak daun."
        },
        {
            "judul": "Kasus Uji 3: Busuk Akar Pythium (Aturan SL-R06)",
            "gejala": ["SL-G06", "SL-G10", "SL-G11", "SL-G15", "SL-G16", "SL-G17"],
            "target": "SL-P06 (Busuk Akar)",
            "keterangan": "Pengujian pemenuhan aturan SL-R06 pada kerusakan perakaran."
        },
        {
            "judul": "Kasus Uji 4: Layu Bakteri Ralstonia (Aturan SL-R07)",
            "gejala": ["SL-G06", "SL-G07", "SL-G11", "SL-G12", "SL-G18"],
            "target": "SL-P07 (Layu Bakteri)",
            "keterangan": "Pengujian pemenuhan aturan SL-R07 dengan indikator uji aliran bakteri positif."
        },
        {
            "judul": "Kasus Uji 5: Layu Fusarium (Aturan SL-R05)",
            "gejala": ["SL-G06", "SL-G11", "SL-G12", "SL-G13", "SL-G14"],
            "target": "SL-P05 (Layu Fusarium)",
            "keterangan": "Pengujian pemenuhan aturan SL-R05 dengan indikator vaskular non-lendir."
        }
    ]
}

# ==============================================================================
# 4. PARAMETER HIDROPONIK OPTIMAL & BERKELANJUTAN (SUSTAINABLE HYDRO GUIDE)
# ==============================================================================

PARAMETER_HIDROPONIK = {
    "Pakcoy": {
        "nama_latin": "Brassica rapa subsp. chinensis",
        "ph_min": 6.0,
        "ph_max": 7.0,
        "ph_ideal": "6.0 – 6.8",
        "ppm_min": 750,
        "ppm_max": 1100,
        "ppm_ideal": "800 – 1050 PPM",
        "ec_min": 1.5,
        "ec_max": 2.2,
        "ec_ideal": "1.6 – 2.0 mS/cm",
        "suhu_air_min": 18,
        "suhu_air_max": 25,
        "suhu_air_ideal": "20 – 24°C",
        "suhu_lingkungan": "22 – 28°C",
        "waktu_panen": "28 – 35 Hari Setelah Semai (HSS)",
        "kebutuhan_cahaya": "14.000 – 20.000 Lux (6–8 Jam Sinar Penuh)",
        "tips_khusus": [
            "Pakcoy membutuhkan kalsium (Ca) yang stabil untuk mencegah tip-burn di ujung daun.",
            "Jaga suhu larutan di bawah 25°C untuk mencegah serangan jamur akar dan bolting dini.",
            "Berikan aerasi yang cukup agar oksigen terlarut tetap tinggi di musim panas."
        ]
    },
    "Selada": {
        "nama_latin": "Lactuca sativa",
        "ph_min": 5.5,
        "ph_max": 6.5,
        "ph_ideal": "5.6 – 6.2",
        "ppm_min": 550,
        "ppm_max": 900,
        "ppm_ideal": "600 – 850 PPM",
        "ec_min": 1.1,
        "ec_max": 1.8,
        "ec_ideal": "1.2 – 1.6 mS/cm",
        "suhu_air_min": 16,
        "suhu_air_max": 24,
        "suhu_air_ideal": "18 – 22°C",
        "suhu_lingkungan": "20 – 26°C",
        "waktu_panen": "35 – 45 Hari Setelah Semai (HSS)",
        "kebutuhan_cahaya": "12.000 – 18.000 Lux (Hindari Terik Ekstrem Siang Hari)",
        "tips_khusus": [
            "Selada sangat rentan tip burn jika evaporasi terlalu tinggi; gunakan paranet 50–65%.",
            "Suhu air tandon di atas 25°C memicu bakteri busuk lunak (Erwinia) dan rasa pahit pada selada.",
            "Rutin ganti air tandon setiap 10–14 hari untuk mencegah penumpukan garam ballast."
        ]
    }
}
