import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Sistem Pakar Diagnosis Malaria",
    page_icon="🦟",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    .main { background-color: #f0f4f8; }

    .landing-box {
        background: linear-gradient(135deg, #A0D5EB 0%, #FFFCCC 100%);
        border-radius: 20px;
        padding: 3rem 2.5rem;
        color: maroon;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(30,120,60,0.22);
    }
    .landing-box h1 { font-size: 2.5rem; margin: 0; font-weight: 900; }
    .landing-box p  { font-size: 1.1rem; margin: 0.7rem 0 0; opacity: 0.93; }

    .role-card {
        background: white;
        border-radius: 18px;
        padding: 2.5rem 2rem;
        text-align: center;
        box-shadow: 0 4px 34px rgba(0,0,0,0.10);
        transition: transform 0.15s;
        cursor: pointer;
        border: 3px solid transparent;
    }
    .role-card:hover { transform: translateY(-4px); }
    .role-card-pakar { border-color: #4C7A8C; }
    .role-card-user  { border-color: #3498db; }
    .role-icon  { font-size: 3.5rem; margin-bottom: 1rem; }
    .role-title { font-size: 1.5rem; font-weight: 800; margin-bottom: 0.5rem; }
    .role-desc  { color: #7f8c8d; font-size: 0.95rem; }

    .hero-box {
        background: linear-gradient(135deg, #1a6b3c 0%, #A0D5EB 100%);
        border-radius: 16px;
        padding: 1.6rem 2.5rem;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(30,120,60,0.18);
    }
    .hero-box h1 { font-size: 1.9rem; margin: 0; font-weight: 800; }
    .hero-box p  { font-size: 0.98rem; margin: 0.3rem 0 0; opacity: 0.92; }

    .hero-box-blue {
        background: linear-gradient(135deg, #ADE1FF 0%, #254E66 100%);
        border-radius: 16px;
        padding: 1.6rem 2.5rem;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(30,80,140,0.18);
    }
    .hero-box-blue h1 { font-size: 1.9rem; margin: 0; font-weight: 800; }
    .hero-box-blue p  { font-size: 0.98rem; margin: 0.3rem 0 0; opacity: 0.92; }

    .card {
        background: white;
        border-radius: 14px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 16px rgba(0,0,0,0.07);
        border-left: 5px solid #2ecc71;
    }
    .card-danger  { border-left-color: #e74c3c; }
    .card-warning { border-left-color: #f39c12; }
    .card-info    { border-left-color: #3498db; }
    .card-blue    { border-left-color: #3498db; }

    .dialog-box {
        background: #f8fbff;
        border: 2px solid #3498db;
        border-radius: 14px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 12px rgba(52,152,219,0.10);
    }
    .dialog-question {
        font-size: 1.15rem;
        font-weight: 700;
        color: #1a5276;
        margin-bottom: 0.8rem;
    }
    .dialog-progress {
        font-size: 0.82rem;
        color: #7f8c8d;
        margin-bottom: 0.3rem;
    }
    .dialog-desc {
        font-size: 0.88rem;
        color: #7f8c8d;
        margin-top: -0.3rem;
        margin-bottom: 0.8rem;
        font-style: italic;
    }

    .symptom-desc { color: #7f8c8d; font-size: 0.85rem; margin-top: -4px; }

    .sidebar-info {
        background: #eafaf1;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
        border: 1px solid #a9dfbf;
    }
    .sidebar-info-blue {
        background: #eaf4fb;
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
        border: 1px solid #aed6f1;
    }

    .step-pill {
        background: #2ecc71;
        color: white;
        border-radius: 50px;
        padding: 0.25rem 0.9rem;
        font-size: 0.82rem;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 0.5rem;
    }
    .step-pill-blue {
        background: #3498db;
        color: white;
        border-radius: 50px;
        padding: 0.25rem 0.9rem;
        font-size: 0.82rem;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 0.5rem;
    }

    .note-box {
        background: #eaf4fb;
        border: 1px solid #aed6f1;
        border-radius: 10px;
        padding: 0.9rem 1.2rem;
        margin: 1rem 0;
        color: #1a5276;
        font-size: 0.9rem;
    }
    .note-box-green {
        background: #eafaf1;
        border: 1px solid #a9dfbf;
        border-radius: 10px;
        padding: 0.9rem 1.2rem;
        margin: 1rem 0;
        color: #1a6b3c;
        font-size: 0.9rem;
    }

    .footer {
        text-align: center;
        color: #95a5a6;
        font-size: 0.82rem;
        margin-top: 3rem;
        padding: 1rem;
    }

    .badge-role {
        display: inline-block;
        border-radius: 50px;
        padding: 0.2rem 0.85rem;
        font-size: 0.8rem;
        font-weight: 700;
        margin-left: 0.5rem;
        vertical-align: middle;
    }
    .badge-pakar { background: #d5f5e3; color: #1a6b3c; }
    .badge-user  { background: #d6eaf8; color: #1a5276; }

    .fc-rule-active {
        background: #eafaf1;
        border: 1.5px solid #2ecc71;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        margin-bottom: 0.4rem;
        font-size: 0.88rem;
    }
    .fc-rule-inactive {
        background: #fdfefe;
        border: 1.5px solid #e0e0e0;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        margin-bottom: 0.4rem;
        font-size: 0.88rem;
        color: #aaa;
    }

    .fc-step {
        background: white;
        border: 1.5px solid #aed6f1;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        margin-bottom: 0.35rem;
        font-size: 0.87rem;
        font-family: monospace;
    }
    .fc-step-header {
        font-weight: 700;
        color: #1a5276;
        margin-bottom: 0.2rem;
        font-family: sans-serif;
    }

    #MainMenu { visibility: hidden; }
    footer     { visibility: hidden; }
    .stSlider > label { font-size: 0.95rem !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# DATA GEJALA (G001–G020)
# ─────────────────────────────────────────────────────────────
GEJALA = {
    "G001": {"nama": "Demam",                        "ket": "Suhu tubuh meningkat di atas normal"},
    "G002": {"nama": "Menggigil",                    "ket": "Tubuh gemetar tidak terkontrol"},
    "G003": {"nama": "Berkeringat",                  "ket": "Keringat berlebihan, terutama malam hari"},
    "G004": {"nama": "Sakit Kepala",                 "ket": "Nyeri di kepala, bisa berdenyut"},
    "G005": {"nama": "Hilang Kesadaran / Pingsan",   "ket": "Kehilangan kesadaran sesaat atau sepenuhnya"},
    "G006": {"nama": "Anemia",                       "ket": "Pucat, lemas akibat kekurangan sel darah merah"},
    "G007": {"nama": "Denyut Nadi Melambat",         "ket": "Detak jantung lebih lambat dari normal"},
    "G008": {"nama": "Muncul Bintik Merah",          "ket": "Ruam atau bintik-bintik merah di kulit"},
    "G009": {"nama": "Badan Lesu / Lemah",           "ket": "Tidak bertenaga, mudah lelah"},
    "G010": {"nama": "Muka Merah",                   "ket": "Wajah tampak kemerahan"},
    "G011": {"nama": "Muntah-muntah",                "ket": "Mual disertai muntah berulang"},
    "G012": {"nama": "Diare",                        "ket": "Buang air besar encer lebih dari 3x/hari"},
    "G013": {"nama": "Pegal-pegal",                  "ket": "Nyeri dan kaku di seluruh tubuh"},
    "G014": {"nama": "Kejang-kejang",                "ket": "Kontraksi otot tidak terkontrol"},
    "G015": {"nama": "Dehidrasi",                    "ket": "Kekurangan cairan tubuh"},
    "G016": {"nama": "Sesak Nafas",                  "ket": "Sulit bernapas, napas pendek"},
    "G017": {"nama": "Mual",                         "ket": "Rasa tidak nyaman di perut, ingin muntah"},
    "G018": {"nama": "Gagal Ginjal",                 "ket": "Penurunan fungsi ginjal secara mendadak"},
    "G019": {"nama": "Nyeri Otot",                   "ket": "Nyeri pada otot-otot tubuh"},
    "G020": {"nama": "Kurang Nafsu Makan",           "ket": "Tidak selera makan"},
}

# Urutan gejala sesuai dokumen (G001 → G020), dipakai untuk mode dialog
URUTAN_GEJALA = ["G001","G002","G003","G004","G005","G006","G007","G008","G009","G010",
                 "G011","G012","G013","G014","G015","G016","G017","G018","G019","G020"]

# ─────────────────────────────────────────────────────────────
# RULES + CF PAKAR
# Gejala per rule  → dokumen hal. 8
# Nilai CF pakar   → tabel dokumen hal. 9 (global per gejala)
# ─────────────────────────────────────────────────────────────
RULES = {
    "P001": {
        "nama":   "Malaria Tertiana",
        "latin":  "Plasmodium vivax",
        "warna":  "#2ecc71",
        "icon":   "🟢",
        "info":   "Demam berulang setiap 2 hari. Umumnya tidak mengancam jiwa jika segera ditangani.",
        "detail": "Malaria Tertiana disebabkan oleh Plasmodium vivax. Siklus demam terjadi setiap 48 jam (setiap 2 hari sekali). Biasanya tidak fatal, tetapi dapat menyebabkan anemia dan pembesaran limpa jika tidak ditangani. Dapat kambuh berbulan-bulan setelah infeksi awal.",
        # Rule P001: Demam, Menggigil, Berkeringat, Muka Merah, Pegal-pegal, Kurang Nafsu Makan
        "gejala_cf": {
            "G001": 0.8,   # Demam
            "G002": 0.6,   # Menggigil
            "G003": 0.7,   # Berkeringat
            "G010": 0.4,   # Muka Merah
            "G013": 0.6,   # Pegal-pegal
            "G020": 0.5,   # Kurang Nafsu Makan
        },
    },
    "P002": {
        "nama":   "Malaria Tropika",
        "latin":  "Plasmodium falciparum",
        "warna":  "#e74c3c",
        "icon":   "🔴",
        "info":   "Jenis malaria paling berbahaya. Dapat menyebabkan komplikasi berat hingga kematian.",
        "detail": "Malaria Tropika adalah jenis paling mematikan dan paling umum di dunia. Disebabkan oleh Plasmodium falciparum. Dapat menyerang otak (malaria serebral), menyebabkan gagal ginjal, anemia berat, dan kematian jika terlambat ditangani. Membutuhkan penanganan medis segera.",
        # Rule P002: Demam, Menggigil, Hilang Kesadaran, Anemia, Denyut Nadi Melambat,
        #            Muntah-muntah, Diare, Pegal-pegal, Kejang-kejang, Dehidrasi,
        #            Mual, Gagal Ginjal, Kurang Nafsu Makan
        "gejala_cf": {
            "G001": 0.8,   # Demam
            "G002": 0.6,   # Menggigil
            "G005": 0.6,   # Hilang Kesadaran
            "G006": 0.7,   # Anemia
            "G007": 0.4,   # Denyut Nadi Melambat
            "G011": 0.8,   # Muntah-muntah
            "G012": 0.5,   # Diare
            "G013": 0.6,   # Pegal-pegal
            "G014": 0.8,   # Kejang-kejang
            "G015": 0.5,   # Dehidrasi
            "G017": 0.6,   # Mual
            "G018": 0.8,   # Gagal Ginjal
            "G020": 0.5,   # Kurang Nafsu Makan
        },
    },
    "P003": {
        "nama":   "Malaria Quartana",
        "latin":  "Plasmodium malariae",
        "warna":  "#f39c12",
        "icon":   "🟡",
        "info":   "Demam berulang setiap 3 hari. Bisa bertahan dalam darah bertahun-tahun.",
        "detail": "Malaria Quartana disebabkan oleh Plasmodium malariae. Siklus demam terjadi setiap 72 jam (setiap 3 hari sekali). Parasit dapat bertahan dalam darah selama bertahun-tahun bahkan puluhan tahun tanpa gejala. Dapat menyebabkan sindrom nefrotik pada anak-anak.",
        # Rule P003: Demam, Menggigil, Sakit Kepala, Hilang Kesadaran, Badan Lesu/Lemah,
        #            Pegal-pegal, Kejang-kejang, Sesak Nafas, Nyeri Otot, Kurang Nafsu Makan
        "gejala_cf": {
            "G001": 0.8,   # Demam
            "G002": 0.6,   # Menggigil
            "G004": 0.6,   # Sakit Kepala
            "G005": 0.6,   # Hilang Kesadaran
            "G009": 0.6,   # Badan Lesu/Lemah
            "G013": 0.6,   # Pegal-pegal
            "G014": 0.8,   # Kejang-kejang
            "G016": 0.5,   # Sesak Nafas
            "G019": 0.6,   # Nyeri Otot
            "G020": 0.5,   # Kurang Nafsu Makan
        },
    },
    "P004": {
        "nama":   "Malaria Ovale",
        "latin":  "Plasmodium ovale",
        "warna":  "#3498db",
        "icon":   "🔵",
        "info":   "Mirip Malaria Tertiana, relatif lebih ringan. Umum di Afrika sub-Sahara.",
        "detail": "Malaria Ovale disebabkan oleh Plasmodium ovale. Mirip dengan Malaria Tertiana namun umumnya lebih ringan. Siklus demam setiap 48 jam. Memiliki stadium dorman (hipnozoit) di hati yang bisa menyebabkan kambuh. Paling umum ditemukan di Afrika Barat dan sebagian Asia.",
        # Rule P004: Demam, Berkeringat, Hilang Kesadaran, Anemia, Muncul Bintik Merah,
        #            Pegal-pegal, Sesak Nafas, Kurang Nafsu Makan
        "gejala_cf": {
            "G001": 0.8,   # Demam
            "G003": 0.7,   # Berkeringat
            "G005": 0.6,   # Hilang Kesadaran
            "G006": 0.7,   # Anemia
            "G008": 0.6,   # Muncul Bintik Merah
            "G013": 0.6,   # Pegal-pegal
            "G016": 0.5,   # Sesak Nafas
            "G020": 0.5,   # Kurang Nafsu Makan
        },
    },
}

CF_LABEL_USER = ["Tidak", "Tidak Tahu", "Sedikit Yakin", "Cukup Yakin", "Yakin", "Sangat Yakin"]
CF_NILAI_MAP  = {
    "Tidak": 0.0, "Tidak Tahu": 0.2, "Sedikit Yakin": 0.4,
    "Cukup Yakin": 0.6, "Yakin": 0.8, "Sangat Yakin": 1.0,
}

KELOMPOK = {
    "🌡️ Gejala Umum":       ["G001","G002","G003","G004","G009","G013","G020"],
    "⚠️ Gejala Berat":      ["G005","G014","G016","G018"],
    "🩸 Gejala Darah":      ["G006","G007","G008"],
    "🤢 Gejala Pencernaan": ["G011","G012","G015","G017"],
    "💊 Gejala Lainnya":    ["G010","G019"],
}

# ─────────────────────────────────────────────────────────────
# CORE FUNCTIONS
# ─────────────────────────────────────────────────────────────

def forward_chaining(user_cf: dict):
    """
    Forward Chaining + Certainty Factor sesuai dokumen.
    - Gejala diproses dalam urutan G001→G020 (deterministik, sesuai dokumen hal. 3-7)
    - Rule fired jika ≥1 gejala dalam rule ada di fakta aktif
    - CF(H|E) = CF_user × CF_pakar  (per gejala yang cocok)
    - Kombinasi: CF_baru = CF_lama + CF_baru × (1 - CF_lama)
    """
    fakta_aktif = {g for g, v in user_cf.items() if v > 0}
    hasil, detail, fc_trace = {}, {}, {}

    for kode_p, rule in RULES.items():
        gejala_rule  = set(rule["gejala_cf"].keys())
        # Gejala yang cocok diurutkan sesuai urutan dokumen G001→G020 (deterministik)
        gejala_cocok_ordered = [g for g in URUTAN_GEJALA if g in fakta_aktif and g in gejala_rule]
        gejala_tidak = gejala_rule - fakta_aktif
        rule_fired   = len(gejala_cocok_ordered) > 0

        fc_trace[kode_p] = {
            "fired":        rule_fired,
            "gejala_cocok": set(gejala_cocok_ordered),
            "gejala_tidak": gejala_tidak,
            "total_rule":   len(gejala_rule),
        }

        cf_list, detail_gejala = [], []
        if rule_fired:
            for g in gejala_cocok_ordered:
                cf_user  = user_cf[g]
                cf_pakar = rule["gejala_cf"][g]
                cf_he    = cf_user * cf_pakar
                if cf_he > 0:
                    cf_list.append(cf_he)
                    detail_gejala.append({
                        "gejala":   GEJALA[g]["nama"],
                        "cf_user":  cf_user,
                        "cf_pakar": cf_pakar,
                        "cf_he":    round(cf_he, 4),
                    })

        cf_final       = _kombinasi_dengan_trace(cf_list)
        hasil[kode_p]  = cf_final["hasil"]
        detail[kode_p] = detail_gejala
        # Simpan trace kombinasi untuk ditampilkan
        fc_trace[kode_p]["kombinasi_trace"] = cf_final["trace"]
        fc_trace[kode_p]["cf_final"]        = cf_final["hasil"]

    return hasil, detail, fc_trace


def _kombinasi_dengan_trace(cf_list):
    """Kombinasi CF dengan menyimpan tiap langkah untuk ditampilkan."""
    if not cf_list:
        return {"hasil": 0.0, "trace": []}
    r     = cf_list[0]
    trace = [{"langkah": 1, "nilai": round(r, 4), "rumus": f"CF1 = {round(cf_list[0],4)}"}]
    for i, cf in enumerate(cf_list[1:], start=2):
        r_baru = r + cf * (1 - r)
        trace.append({
            "langkah": i,
            "nilai":   round(r_baru, 4),
            "rumus":   f"CF{i-1} ({round(r,4)}) + CF{i} ({round(cf,4)}) × (1 - {round(r,4)}) = {round(r_baru,4)}",
        })
        r = r_baru
    return {"hasil": round(r, 4), "trace": trace}


def label_keyakinan(pct):
    if pct >= 80:   return "Sangat Tinggi", "#1a6b3c"
    elif pct >= 60: return "Tinggi",        "#2ecc71"
    elif pct >= 40: return "Sedang",        "#f39c12"
    elif pct >= 20: return "Rendah",        "#e67e22"
    else:           return "Sangat Rendah", "#e74c3c"


# ─────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────
if "role"           not in st.session_state: st.session_state["role"]           = None
if "arsip"          not in st.session_state: st.session_state["arsip"]          = []
if "dialog_step"    not in st.session_state: st.session_state["dialog_step"]    = 0
if "dialog_answers" not in st.session_state: st.session_state["dialog_answers"] = {}
if "dialog_done"    not in st.session_state: st.session_state["dialog_done"]    = False


# ─────────────────────────────────────────────────────────────
# LANDING PAGE
# ─────────────────────────────────────────────────────────────
if st.session_state["role"] is None:
    st.markdown("""
    <div class="landing-box">
        <div style="font-size:3rem;margin-bottom:0.5rem">🦟</div>
        <h1>Sistem Pakar Diagnosis Malaria</h1>
        <p>Identifikasi jenis malaria berdasarkan gejala menggunakan metode
        <b>Forward Chaining</b> &amp; <b>Certainty Factor (CF)</b></p>
        <p style="opacity:0.75;font-size:0.9rem;margin-top:0.8rem">Silakan pilih peran Anda untuk melanjutkan</p>
    </div>
    """, unsafe_allow_html=True)

    col_pakar, col_user = st.columns(2)
    with col_pakar:
        st.markdown("""
        <div class="role-card role-card-pakar">
            <div class="role-icon">🔬</div>
            <div class="role-title" style="color:#2F5563">Pakar / Admin</div>
            <div class="role-desc">
                Akses penuh: tabel gejala &amp; rules dengan kode + nilai CF,
                trace Forward Chaining, tentang metode, skala keyakinan,
                dan arsip hasil konsultasi pasien.
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🔬 Masuk sebagai Pakar", use_container_width=True, type="secondary"):
            st.session_state["role"] = "pakar"
            st.rerun()

    with col_user:
        st.markdown("""
        <div class="role-card role-card-user">
            <div class="role-icon">🩺</div>
            <div class="role-title" style="color:#1a5276">Pengguna / Pasien</div>
            <div class="role-desc">
                Konsultasi gejala satu per satu seperti dialog dokter–pasien,
                lihat hasil diagnosis, dan informasi jenis-jenis malaria.
            </div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("🩺 Masuk sebagai Pengguna", use_container_width=True):
            st.session_state["role"] = "user"
            st.rerun()

    st.markdown("""
    <div class="footer">
        🦟 Sistem Pakar Diagnosis Malaria &nbsp;|&nbsp;
        Forward Chaining + Certainty Factor (CF) &nbsp;|&nbsp;
        ⚕️ Bukan pengganti diagnosis dokter
    </div>
    """, unsafe_allow_html=True)
    st.stop()


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
role = st.session_state["role"]
with st.sidebar:
    badge       = "🔬 Pakar"    if role == "pakar" else "🩺 Pengguna"
    badge_class = "badge-pakar" if role == "pakar" else "badge-user"
    st.markdown(f"<b>Mode aktif:</b> <span class='badge-role {badge_class}'>{badge}</span>",
                unsafe_allow_html=True)
    if st.button("🔄 Ganti Peran", use_container_width=True):
        for k in list(st.session_state.keys()):
            if k != "arsip": del st.session_state[k]
        st.rerun()
    st.markdown("---")


# ═══════════════════════════════════════════════════════════════
# MODE PAKAR
# ═══════════════════════════════════════════════════════════════
if role == "pakar":

    with st.sidebar:
        st.markdown("### 🔬 Panel Pakar")
        st.markdown("""
        <div class="sidebar-info">
        <b>Akses Pakar:</b><br>
        • Tabel gejala + kode + CF<br>
        • Rules &amp; trace Forward Chaining<br>
        • Diagram Pohon FC <br>
        • Tentang metode FC + CF<br>
        • Skala keyakinan lengkap<br>
        • Arsip hasil konsultasi
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📊 Skala Keyakinan (CF)")
        st.dataframe(pd.DataFrame({
            "Label":    CF_LABEL_USER,
            "Nilai CF": [0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
        }), hide_index=True, use_container_width=True)
        st.caption("CF = 0 → Tidak ada keyakinan\nCF = 1 → Keyakinan penuh")
        st.markdown("---")
        st.caption("⚕️ Data ini hanya untuk keperluan sistem pakar.")

    st.markdown("""
    <div class="hero-box">
        <div>
            <h1>🔬 Panel Pakar — Sistem Diagnosis Malaria</h1>
            <p>Forward Chaining + Certainty Factor | Kelola data, trace inferensi, dan arsip konsultasi</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab_gejala, tab_pohon, tab_metode, tab_arsip = st.tabs([
        "📋 Tabel Gejala & Rules", "🌳 Diagram Pohon FC", "ℹ️ Tentang Metode", "🗂️ Arsip Hasil"
    ])

    # ── Tab 1: Tabel Gejala & Rules ──────────────────────────
    with tab_gejala:
        st.markdown("## 📋 Tabel Gejala & Rules Sistem Pakar")
        st.markdown("""
        <div class="note-box-green">
        📌 Tabel ini menampilkan seluruh gejala beserta nilai CF pakar per rule sesuai jurnal.
        </div>
        """, unsafe_allow_html=True)

        rows = []
        for kode_g, info_g in GEJALA.items():
            row = {"Kode": kode_g, "Gejala": info_g["nama"], "Keterangan": info_g["ket"]}
            for kode_p, rule in RULES.items():
                cf_val = rule["gejala_cf"].get(kode_g)
                row[f"{rule['icon']} {rule['nama'].split()[1]} CF"] = cf_val if cf_val is not None else "—"
            rows.append(row)
        st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True, height=520)

        st.markdown("---")
        st.markdown("## 📐 Rules Forward Chaining (IF … THEN …)")
        cols = st.columns(2)
        for i, (kode_p, rule) in enumerate(RULES.items()):
            with cols[i % 2]:
                gejala_rows = "".join([
                    f"<tr><td><code>{g}</code></td><td>{GEJALA[g]['nama']}</td>"
                    f"<td style='color:{rule['warna']};font-weight:700'>{cf}</td></tr>"
                    for g, cf in rule["gejala_cf"].items()
                ])
                card_cls = ("card-danger"  if kode_p == "P002" else
                            "card-warning" if kode_p == "P003" else
                            "card-info"    if kode_p == "P004" else "")
                st.markdown(f"""
                <div class="card {card_cls}">
                    <h4>{rule['icon']} {rule['nama']}
                    <code style="font-size:0.75rem;background:#f0f4f8;
                    padding:0.1rem 0.4rem;border-radius:4px">{kode_p}</code></h4>
                    <i style="color:#7f8c8d">{rule['latin']}</i>
                    <p style="font-size:0.82rem;margin:0.5rem 0 0.2rem">
                        <b>IF</b> gejala cocok <b>THEN</b> hitung CF → <b>{rule['nama']}</b>
                    </p>
                    <table style="width:100%;margin-top:0.5rem;font-size:0.85rem;border-collapse:collapse">
                        <thead><tr style="border-bottom:2px solid #eee">
                            <th align="left">Kode</th><th align="left">Gejala</th><th align="left">CF Pakar</th>
                        </tr></thead>
                        <tbody>{gejala_rows}</tbody>
                    </table>
                </div>
                """, unsafe_allow_html=True)

    # ── Tab 2: Diagram Pohon FC ──────────────────────────────
    with tab_pohon:
        st.markdown("## 🌳 Diagram Pohon Penelusuran Forward Chaining")
        st.markdown("""
        <div class="note-box">
        📌 Diagram ini merepresentasikan pohon penelusuran FC sesuai jurnal (hal. 2).
        Sistem menelusuri dari <b>R (Root)</b> → Gejala 1 (Demam) → cabang ke masing-masing penyakit.
        </div>
        """, unsafe_allow_html=True)

        # Bangun diagram pohon menggunakan Plotly
        # Struktur: R → G1(Demam) → percabangan ke P1, P2, P3, P4
        # sesuai dengan pohon di dokumen hal 2

        # Node positions (x, y) — layout manual mengikuti dokumen
        nodes = {
            "R":    (0,    10,  "R",    "#555"),
            # Gejala shared (G001=Demam selalu jadi gerbang awal)
            "G1":   (0,    9,   "1",    "#3498db"),
            # Cabang ke 4 penyakit dimulai dari G001
            # P001 branch
            "B1_G2": (-3,  8,   "2",   "#2ecc71"),
            "B1_G3": (-3,  7,   "3",   "#2ecc71"),
            "B1_G10":(-3,  6,   "10",  "#2ecc71"),
            "B1_G13":(-3,  5,   "13",  "#2ecc71"),
            "B1_G20":(-3,  4,   "20",  "#2ecc71"),
            "P1":    (-3,  3,   "P1",  "#2ecc71"),
            # P002 branch
            "B2_G2": (-1,  8,   "2",   "#e74c3c"),
            "B2_G5": (-1,  7,   "5",   "#e74c3c"),
            "B2_G6": (-1,  6,   "6",   "#e74c3c"),
            "B2_G7": (-1,  5,   "7",   "#e74c3c"),
            "B2_G11":(-1,  4,   "11",  "#e74c3c"),
            "B2_G12":(-1,  3,   "12",  "#e74c3c"),
            "B2_G13":(-1,  2,   "13",  "#e74c3c"),
            "B2_G14":(-1,  1,   "14",  "#e74c3c"),
            "B2_G15":(-1,  0,   "15",  "#e74c3c"),
            "B2_G17":(-1, -1,   "17",  "#e74c3c"),
            "B2_G18":(-1, -2,   "18",  "#e74c3c"),
            "B2_G20":(-1, -3,   "20",  "#e74c3c"),
            "P2":    (-1, -4,   "P2",  "#e74c3c"),
            # P003 branch
            "B3_G2": (1,   8,   "2",   "#f39c12"),
            "B3_G4": (1,   7,   "4",   "#f39c12"),
            "B3_G5": (1,   6,   "5",   "#f39c12"),
            "B3_G9": (1,   5,   "9",   "#f39c12"),
            "B3_G13":(1,   4,   "13",  "#f39c12"),
            "B3_G14":(1,   3,   "14",  "#f39c12"),
            "B3_G16":(1,   2,   "16",  "#f39c12"),
            "B3_G19":(1,   1,   "19",  "#f39c12"),
            "B3_G20":(1,   0,   "20",  "#f39c12"),
            "P3":    (1,  -1,   "P3",  "#f39c12"),
            # P004 branch
            "B4_G3": (3,   8,   "3",   "#3498db"),
            "B4_G5": (3,   7,   "5",   "#3498db"),
            "B4_G6": (3,   6,   "6",   "#3498db"),
            "B4_G8": (3,   5,   "8",   "#3498db"),
            "B4_G13":(3,   4,   "13",  "#3498db"),
            "B4_G16":(3,   3,   "16",  "#3498db"),
            "B4_G20":(3,   2,   "20",  "#3498db"),
            "P4":    (3,   1,   "P4",  "#3498db"),
        }

        # Edges
        edges = [
            ("R","G1"),
            # P001
            ("G1","B1_G2"),("B1_G2","B1_G3"),("B1_G3","B1_G10"),
            ("B1_G10","B1_G13"),("B1_G13","B1_G20"),("B1_G20","P1"),
            # P002
            ("G1","B2_G2"),("B2_G2","B2_G5"),("B2_G5","B2_G6"),
            ("B2_G6","B2_G7"),("B2_G7","B2_G11"),("B2_G11","B2_G12"),
            ("B2_G12","B2_G13"),("B2_G13","B2_G14"),("B2_G14","B2_G15"),
            ("B2_G15","B2_G17"),("B2_G17","B2_G18"),("B2_G18","B2_G20"),("B2_G20","P2"),
            # P003
            ("G1","B3_G2"),("B3_G2","B3_G4"),("B3_G4","B3_G5"),
            ("B3_G5","B3_G9"),("B3_G9","B3_G13"),("B3_G13","B3_G14"),
            ("B3_G14","B3_G16"),("B3_G16","B3_G19"),("B3_G19","B3_G20"),("B3_G20","P3"),
            # P004
            ("G1","B4_G3"),("B4_G3","B4_G5"),("B4_G5","B4_G6"),
            ("B4_G6","B4_G8"),("B4_G8","B4_G13"),("B4_G13","B4_G16"),
            ("B4_G16","B4_G20"),("B4_G20","P4"),
        ]

        # Build plotly figure
        ex, ey = [], []
        for src, dst in edges:
            x0, y0 = nodes[src][0], nodes[src][1]
            x1, y1 = nodes[dst][0], nodes[dst][1]
            ex += [x0, x1, None]
            ey += [y0, y1, None]

        nx = [v[0] for v in nodes.values()]
        ny = [v[1] for v in nodes.values()]
        nlabel = [v[2] for v in nodes.values()]
        ncolor = [v[3] for v in nodes.values()]

        # Determine node shape: square for P1-P4, circle for others
        is_penyakit = [lbl in ("P1","P2","P3","P4") for lbl in nlabel]
        symbols = ["square" if p else "circle" for p in is_penyakit]

        fig_tree = go.Figure()
        fig_tree.add_trace(go.Scatter(
            x=ex, y=ey, mode="lines",
            line=dict(color="#aaa", width=1.5),
            hoverinfo="none"
        ))
        fig_tree.add_trace(go.Scatter(
            x=nx, y=ny, mode="markers+text",
            marker=dict(size=30, color=ncolor, symbol=symbols,
                        line=dict(color="white", width=2)),
            text=nlabel,
            textfont=dict(size=11, color="white"),
            textposition="middle center",
            hovertemplate="<b>%{text}</b><extra></extra>",
        ))

        # Legend annotations
        legend_items = [
            ("🟢 P1 = Malaria Tertiana",  "#2ecc71", -4.5, -1),
            ("🔴 P2 = Malaria Tropika",   "#e74c3c", -4.5, -2),
            ("🟡 P3 = Malaria Quartana",  "#f39c12", -4.5, -3),
            ("🔵 P4 = Malaria Ovale",     "#3498db", -4.5, -4),
        ]
        for txt, col, lx, ly in legend_items:
            fig_tree.add_annotation(x=lx, y=ly, text=f"<b>{txt}</b>",
                                    showarrow=False, font=dict(color=col, size=12),
                                    xanchor="left")

        fig_tree.add_annotation(
            x=0, y=10.6,
            text="<b>R = Root (Mulai)</b>",
            showarrow=False, font=dict(color="#555", size=11), xanchor="center"
        )
        fig_tree.add_annotation(
            x=0, y=9.6,
            text="<b>1 = G001 Demam (gejala pertama)</b>",
            showarrow=False, font=dict(color="#3498db", size=11), xanchor="center"
        )

        fig_tree.update_layout(
            title="Diagram Pohon Penelusuran Forward Chaining — Sistem Pakar Malaria",
            showlegend=False,
            height=750,
            margin=dict(l=20, r=20, t=60, b=20),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5.5, 5]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5, 12]),
            plot_bgcolor="#f8f9fa",
        )
        st.plotly_chart(fig_tree, use_container_width=True)

        st.markdown("""
        <div class="note-box">
        <b>Keterangan angka dalam node:</b><br>
        Angka = nomor gejala (1=G001 Demam, 2=G002 Menggigil, dst.)<br>
        Kotak = penyakit (P1–P4) | Lingkaran = node gejala<br>
        Warna cabang: 🟢 P1 Tertiana | 🔴 P2 Tropika | 🟡 P3 Quartana | 🔵 P4 Ovale
        </div>
        """, unsafe_allow_html=True)

    # ── Tab 3: Tentang Metode ────────────────────────────────
    with tab_metode:
        st.markdown("## ℹ️ Tentang Metode Forward Chaining + Certainty Factor")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class="card">
                <h4>⛓️ Forward Chaining (FC)</h4>
                <p><b>Cara kerja:</b></p>
                <ol style="font-size:0.9rem">
                    <li>Sistem mengajukan pertanyaan gejala <b>satu per satu</b> sesuai urutan G001→G020</li>
                    <li>Setiap jawaban user membentuk <b>fakta aktif</b></li>
                    <li>Fakta dicocokkan dengan setiap <b>rule</b> (IF gejala... THEN penyakit)</li>
                    <li>Rule <b>terpicu (fired)</b> jika ≥1 gejala dalam rule cocok dengan fakta</li>
                    <li>Penyakit dengan <b>CF Akhir tertinggi</b> = diagnosis utama</li>
                </ol>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="card card-info">
                <h4>📐 Certainty Factor (CF)</h4>
                <p><b>CF(H|E) per gejala:</b></p>
                <code>CF(H|E) = CF(E)user × CF(E)pakar</code>
                <br><br>
                <p><b>Kombinasi CF:</b></p>
                <code>CF_baru = CF_lama + CF_baru × (1 − CF_lama)</code>
                <br><br>
                <ul style="font-size:0.88rem">
                    <li><b>CF(E)user</b> : keyakinan pengguna (0–1)</li>
                    <li><b>CF(E)pakar</b>: bobot pakar dari tabel</li>
                    <li><b>CF Akhir</b>  : hasil kombinasi semua gejala yang cocok</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 📊 Bobot CF Pakar per Rule")
        rows_chart = []
        for kode_p, rule in RULES.items():
            for g, cf in rule["gejala_cf"].items():
                rows_chart.append({"Penyakit": rule["nama"], "Gejala": GEJALA[g]["nama"],
                                   "CF Pakar": cf, "Warna": rule["warna"]})
        df_chart = pd.DataFrame(rows_chart)
        fig_bobot = px.bar(
            df_chart, x="Gejala", y="CF Pakar", color="Penyakit", barmode="group",
            color_discrete_map={rule["nama"]: rule["warna"] for rule in RULES.values()},
            text="CF Pakar",
            title="Nilai CF Pakar per Gejala per Rule — Kalua et al. (2023)",
        )
        fig_bobot.update_traces(textposition="outside")
        fig_bobot.update_layout(xaxis_tickangle=-45, height=450,
                                margin=dict(t=40, b=120, l=10, r=10))
        st.plotly_chart(fig_bobot, use_container_width=True)

        st.markdown("### 🧮 Contoh Perhitungan ")
        st.markdown("""
        <div class="card card-info">
        <b>Pasien X</b> mengalami: Demam (0.6), Menggigil (0.6), Berkeringat (0.4),
        Muntah-muntah (0.8), Kurang Nafsu Makan (0.6)
        <br><br>
        <b>Rule P001 – Malaria Tertiana</b> (G001, G002, G003, G020 cocok):
        <ul>
            <li>CF(G001) = 0.6 × 0.8 = 0.48</li>
            <li>CF(G002) = 0.6 × 0.6 = 0.36</li>
            <li>CF(G003) = 0.4 × 0.7 = 0.28</li>
            <li>CF(G020) = 0.6 × 0.5 = 0.30</li>
        </ul>
        Kombinasi: 0.48 → 0.6672 → 0.7603 → <b>0.8322 (83.22%)</b> ✓
        <br><br>
        <b>Rule P002 – Malaria Tropika</b> (G001, G002, G011, G020 cocok):
        <ul>
            <li>CF(G001) = 0.6 × 0.8 = 0.48</li>
            <li>CF(G002) = 0.6 × 0.6 = 0.36</li>
            <li>CF(G011) = 0.8 × 0.8 = 0.64</li>
            <li>CF(G020) = 0.6 × 0.5 = 0.30</li>
        </ul>
        Kombinasi: 0.48 → 0.6672 → 0.8802 → <b>0.9161 (91.61%)</b> ✓
        <br><br>
        <b>Kesimpulan:</b> P002 Malaria Tropika tertinggi → diagnosis utama ✓
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 📚 Referensi")
        st.markdown("Kalua, A.L., Veronika H., & Salaki, D.T. (2023). *Sistem Pakar Diagnosa Penyakit Malaria dengan Certainty Factor dan Forward Chaining*. ITSECS Vol.1 No.1, hal. 22–33.")

    # ── Tab 4: Arsip ─────────────────────────────────────────
    with tab_arsip:
        st.markdown("## 🗂️ Arsip Hasil Konsultasi")
        arsip = st.session_state.get("arsip", [])

        if not arsip:
            st.warning("📭 Belum ada data konsultasi. Data tersimpan otomatis setelah pengguna melakukan konsultasi.")
        else:
            st.markdown(f"""
            <div class="note-box-green">📊 Total konsultasi tersimpan: <b>{len(arsip)} data</b></div>
            """, unsafe_allow_html=True)

            col_f1, col_f2 = st.columns(2)
            with col_f1:
                filter_dx = st.selectbox("Filter Diagnosis:",
                    ["Semua"] + [r["nama"] for r in RULES.values()])
            with col_f2:
                if st.button("🗑️ Hapus Semua Arsip", type="secondary"):
                    st.session_state["arsip"] = []
                    st.rerun()

            df_arsip = pd.DataFrame([
                {"No": i+1, "Waktu": a["waktu"], "Nama": a["nama"],
                 "Usia": a["usia"], "JK": a["jk"], "Diagnosis": a["diagnosis"],
                 "CF (%)": f"{a['cf_pct']:.2f}%",
                 "Rule Terpicu": a.get("rules_fired", "-"),
                 "Gejala": a["gejala_count"]}
                for i, a in enumerate(arsip)
            ])
            if filter_dx != "Semua":
                df_arsip = df_arsip[df_arsip["Diagnosis"] == filter_dx]
            st.dataframe(df_arsip, hide_index=True, use_container_width=True)

            st.markdown("### 📄 Detail Per Konsultasi")
            for a in arsip:
                if filter_dx != "Semua" and a["diagnosis"] != filter_dx:
                    continue
                rule_info = next(r for r in RULES.values() if r["nama"] == a["diagnosis"])
                with st.expander(f"[{a['waktu']}] {a['nama']} — {a['diagnosis']} ({a['cf_pct']:.2f}%)"):
                    cd1, cd2 = st.columns(2)
                    with cd1:
                        st.markdown(f"**Pasien:** {a['nama']}  \n**Usia:** {a['usia']} thn | **JK:** {a['jk']}  \n**Waktu:** {a['waktu']}")
                    with cd2:
                        st.markdown(f"**Diagnosis:** {rule_info['icon']} {a['diagnosis']}  \n**CF Akhir:** {a['cf_pct']:.2f}%  \n**Rule Terpicu:** {a.get('rules_fired','-')}  \n**Jumlah Gejala:** {a['gejala_count']}")

                    if a.get("fc_trace"):
                        st.markdown("**Trace Forward Chaining:**")
                        for kp, trace in a["fc_trace"].items():
                            r   = RULES[kp]
                            cls = "fc-rule-active" if trace["fired"] else "fc-rule-inactive"
                            status = "✅ TERPICU" if trace["fired"] else "⬜ Tidak Terpicu"
                            cocok_str = ", ".join([GEJALA[g]["nama"] for g in trace.get("gejala_cocok", [])]) or "—"
                            st.markdown(f"""
                            <div class="{cls}">
                                {r['icon']} <b>{r['nama']}</b> — {status} &nbsp;|&nbsp; Cocok: {cocok_str}
                            </div>
                            """, unsafe_allow_html=True)

                    if a.get("detail_gejala"):
                        st.markdown("**Detail CF gejala (diagnosis utama):**")
                        df_det = pd.DataFrame(a["detail_gejala"])
                        df_det.columns = ["Gejala", "CF User", "CF Pakar", "CF(H|E)"]
                        st.dataframe(df_det, hide_index=True, use_container_width=True)

                    if a.get("ranking"):
                        st.markdown("**Ranking semua penyakit:**")
                        st.dataframe(pd.DataFrame(a["ranking"]), hide_index=True, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# MODE PENGGUNA
# ═══════════════════════════════════════════════════════════════
else:

    with st.sidebar:
        st.markdown("### 🩺 Panduan Penggunaan")
        st.markdown("""
        <div class="sidebar-info-blue">
        <b>Mode Dialog :</b><br>
        1. Pilih tab <b>Konsultasi Dialog </b><br>
        2. Sistem tanya gejala <b>satu per satu</b>
        3. Pilih jawaban keyakinan tiap gejala<br>
        4. Setelah semua gejala dijawab → hasil otomatis muncul<br>
        1. Pilih tab <b>Konsultasi Formulir </b><br>
        2. Centang gejala yang dialami<br>
        3. Pilih tingkat keyakinan<br>
        4. Klik <b>Periksa Gejala Saya</b><br>
        5. Lihat hasil di tab <b>Hasil Diagnosis</b>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 🦠 Jenis Malaria")
        for r in RULES.values():
            st.markdown(f"{r['icon']} **{r['nama']}**  \n*{r['latin']}*")
        st.markdown("---")
        st.caption("⚕️ Sistem ini hanya alat bantu. Konsultasikan dengan dokter untuk diagnosis resmi.")

    st.markdown("""
    <div class="hero-box-blue">
        <h1>🩺 Konsultasi Diagnosis Malaria</h1>
        <p>Jawab pertanyaan gejala dan sistem akan mengidentifikasi jenis malaria yang mungkin Anda alami.</p>
    </div>
    """, unsafe_allow_html=True)

    tab_dialog, tab_form, tab_hasil, tab_info = st.tabs([
        "💬 Konsultasi Dialog", "📋 Konsultasi Formulir", "📊 Hasil Diagnosis", "🦠 Informasi Malaria"
    ])

    # ── Tab: Konsultasi Dialog (sesuai urutan dokumen G001→G020) ──
    with tab_dialog:
        st.markdown("## 💬 Konsultasi Mode Dialog")
        st.markdown("""
        <div class="note-box">
        📌 Sistem mengajukan pertanyaan satu per satu .
        Jawab setiap pertanyaan, lalu klik <b>Lanjut</b>.
        </div>
        """, unsafe_allow_html=True)

        # Data diri (hanya tampil di awal sebelum dialog mulai)
        if st.session_state["dialog_step"] == 0 and not st.session_state["dialog_done"]:
            st.markdown('<div class="step-pill-blue">Data Diri Pasien</div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3)
            with c1: nama_d = st.text_input("👤 Nama", key="d_nama", placeholder="Masukkan nama...")
            with c2: usia_d = st.number_input("🎂 Usia", min_value=1, max_value=120, value=25, key="d_usia")
            with c3: jk_d   = st.selectbox("⚧ Jenis Kelamin", ["Laki-laki","Perempuan"], key="d_jk")
            st.markdown("---")
            if st.button("▶️ Mulai Konsultasi", type="primary", use_container_width=True):
                st.session_state["dialog_step"]    = 1
                st.session_state["dialog_answers"] = {}
                st.session_state["dialog_done"]    = False
                st.rerun()

        elif st.session_state["dialog_done"]:
            # Dialog selesai → tampilkan ringkasan jawaban
            st.success("✅ Semua pertanyaan sudah dijawab! Lihat tab **📊 Hasil Diagnosis**.")
            answers = st.session_state["dialog_answers"]
            rows_ans = []
            for gk in URUTAN_GEJALA:
                val = answers.get(gk, 0.0)
                label = next(k for k, v in CF_NILAI_MAP.items() if v == val)
                rows_ans.append({"Kode": gk, "Gejala": GEJALA[gk]["nama"],
                                 "Jawaban": label, "Nilai CF": val})
            st.dataframe(pd.DataFrame(rows_ans), hide_index=True, use_container_width=True)
            if st.button("🔄 Mulai Ulang Dialog", use_container_width=True):
                st.session_state["dialog_step"]    = 0
                st.session_state["dialog_answers"] = {}
                st.session_state["dialog_done"]    = False
                st.rerun()

        else:
            step = st.session_state["dialog_step"]  # 1..20
            kode_g = URUTAN_GEJALA[step - 1]
            info_g = GEJALA[kode_g]
            total  = len(URUTAN_GEJALA)

            # Progress bar
            st.progress(step / total, text=f"Pertanyaan {step} dari {total}")

            st.markdown(f"""
            <div class="dialog-box">
                <div class="dialog-progress">Pertanyaan {step}/{total} — {kode_g}</div>
                <div class="dialog-question">
                    Sistem: Apakah Anda mengalami <b>{info_g['nama']}</b>?
                </div>
                <div class="dialog-desc">{info_g['ket']}</div>
            </div>
            """, unsafe_allow_html=True)

            jawaban = st.radio(
                "Pilih jawaban:",
                CF_LABEL_USER,
                index=0,
                key=f"dialog_q_{step}",
                horizontal=True,
            )

            col_prev, col_next = st.columns(2)
            with col_prev:
                if step > 1:
                    if st.button("◀️ Kembali", use_container_width=True):
                        st.session_state["dialog_step"] -= 1
                        st.rerun()
            with col_next:
                btn_label = "Lanjut ▶️" if step < total else "✅ Selesai & Lihat Hasil"
                if st.button(btn_label, type="primary", use_container_width=True):
                    st.session_state["dialog_answers"][kode_g] = CF_NILAI_MAP[jawaban]

                    if step == total:
                        # Semua gejala sudah dijawab → jalankan FC
                        user_cf_dialog = st.session_state["dialog_answers"]
                        hasil, detail, fc_trace = forward_chaining(user_cf_dialog)
                        ranking     = sorted(hasil.items(), key=lambda x: x[1], reverse=True)
                        top_kode, top_cf = ranking[0]
                        rules_fired = sum(1 for t in fc_trace.values() if t["fired"])
                        gejala_count = sum(1 for v in user_cf_dialog.values() if v > 0)

                        nama = st.session_state.get("d_nama") or "Pasien"
                        usia = st.session_state.get("d_usia", 25)
                        jk   = st.session_state.get("d_jk", "-")

                        st.session_state.update({
                            "u_hasil":   hasil,
                            "u_detail":  detail,
                            "u_fc_trace":fc_trace,
                            "u_user_cf": user_cf_dialog,
                            "u_nama":    nama,
                            "u_usia":    usia,
                            "u_jk":      jk,
                        })
                        st.session_state["arsip"].append({
                            "waktu":         datetime.now().strftime("%Y-%m-%d %H:%M"),
                            "nama":          nama,
                            "usia":          usia,
                            "jk":            jk,
                            "diagnosis":     RULES[top_kode]["nama"],
                            "cf_pct":        top_cf * 100,
                            "gejala_count":  gejala_count,
                            "rules_fired":   f"{rules_fired}/4 rule",
                            "fc_trace":      fc_trace,
                            "detail_gejala": detail[top_kode],
                            "ranking": [{"Penyakit": RULES[k]["nama"], "CF (%)": f"{v*100:.2f}%"}
                                        for k, v in ranking],
                        })
                        st.session_state["dialog_done"] = True
                        st.rerun()
                    else:
                        st.session_state["dialog_step"] += 1
                        st.rerun()

            # Tampilkan jawaban yang sudah diberikan sebelumnya
            if st.session_state["dialog_answers"]:
                with st.expander(f"📝 Jawaban sebelumnya ({len(st.session_state['dialog_answers'])} gejala)"):
                    prev_rows = []
                    for gk in URUTAN_GEJALA:
                        if gk in st.session_state["dialog_answers"]:
                            val   = st.session_state["dialog_answers"][gk]
                            label = next(k for k, v in CF_NILAI_MAP.items() if v == val)
                            prev_rows.append({"Kode": gk, "Gejala": GEJALA[gk]["nama"],
                                              "Jawaban": label, "Nilai CF": val})
                    st.dataframe(pd.DataFrame(prev_rows), hide_index=True, use_container_width=True)

    # ── Tab: Konsultasi Formulir ─────────────────────────────
    with tab_form:
        st.markdown("## 📋 Konsultasi Mode Formulir")
        st.markdown("""
        <div class="note-box">
        📌 Centang gejala yang dialami dan pilih tingkat keyakinan, lalu klik <b>Periksa Gejala Saya</b>.
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="step-pill-blue">Data Diri</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1: nama_f = st.text_input("👤 Nama", key="f_nama", placeholder="Masukkan nama...")
        with c2: usia_f = st.number_input("🎂 Usia", min_value=1, max_value=120, value=25, key="f_usia")
        with c3: jk_f   = st.selectbox("⚧ Jenis Kelamin", ["Laki-laki","Perempuan"], key="f_jk")

        st.markdown("---")
        mode = st.radio("Cara memilih keyakinan:",
                        ["Menggunakan rentang", "Menggunakan pilihan"], horizontal=True)
        st.markdown("---")

        user_cf_input = {}
        for nama_kel, kode_list in KELOMPOK.items():
            with st.expander(nama_kel, expanded=(nama_kel == "🌡️ Gejala Umum")):
                for kode in kode_list:
                    info = GEJALA[kode]
                    col_check, col_input = st.columns([1, 3])
                    with col_check:
                        aktif = st.checkbox(f"**{info['nama']}**", key=f"f_chk_{kode}", help=info["ket"])
                        st.markdown(f"<span class='symptom-desc'>{info['ket']}</span>", unsafe_allow_html=True)
                    with col_input:
                        if aktif:
                            if "rentang" in mode:
                                idx = st.slider(f"Keyakinan — {info['nama']}:",
                                                min_value=0, max_value=5, value=4, step=1,
                                                key=f"f_sl_{kode}", format="%d")
                                label_terpilih = CF_LABEL_USER[idx]
                                user_cf_input[kode] = CF_NILAI_MAP[label_terpilih]
                                st.caption(f"👉 **{label_terpilih}**")
                            else:
                                pilihan = st.selectbox(f"Keyakinan — {info['nama']}:",
                                                       CF_LABEL_USER, index=4, key=f"f_dd_{kode}")
                                user_cf_input[kode] = CF_NILAI_MAP[pilihan]
                        else:
                            user_cf_input[kode] = 0.0
                            st.markdown("*(tidak dipilih)*")

        st.markdown("---")
        cb1, cb2, cb3 = st.columns([1, 2, 1])
        with cb2:
            hitung = st.button("🔍 Periksa Gejala Saya", use_container_width=True, type="primary")
            reset  = st.button("🔄 Ulangi dari Awal",    use_container_width=True)

        if reset:
            for k in [k for k in st.session_state if k not in ("role","arsip")]:
                del st.session_state[k]
            st.rerun()

        if hitung:
            gejala_dipilih = [k for k, v in user_cf_input.items() if v > 0]
            if not gejala_dipilih:
                st.warning("⚠️ Pilih minimal satu gejala terlebih dahulu.")
            else:
                hasil, detail, fc_trace = forward_chaining(user_cf_input)
                ranking     = sorted(hasil.items(), key=lambda x: x[1], reverse=True)
                top_kode, top_cf = ranking[0]
                rules_fired = sum(1 for t in fc_trace.values() if t["fired"])

                nama = nama_f or "Pasien"
                st.session_state.update({
                    "u_hasil":   hasil,
                    "u_detail":  detail,
                    "u_fc_trace":fc_trace,
                    "u_user_cf": user_cf_input,
                    "u_nama":    nama,
                    "u_usia":    usia_f,
                    "u_jk":      jk_f,
                })
                st.session_state["arsip"].append({
                    "waktu":         datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "nama":          nama,
                    "usia":          usia_f,
                    "jk":            jk_f,
                    "diagnosis":     RULES[top_kode]["nama"],
                    "cf_pct":        top_cf * 100,
                    "gejala_count":  len(gejala_dipilih),
                    "rules_fired":   f"{rules_fired}/4 rule",
                    "fc_trace":      fc_trace,
                    "detail_gejala": detail[top_kode],
                    "ranking": [{"Penyakit": RULES[k]["nama"], "CF (%)": f"{v*100:.2f}%"}
                                for k, v in ranking],
                })
                st.success("Hasil sudah siap! Lihat tab **📊 Hasil Diagnosis**.")

    # ── Tab: Hasil Diagnosis ─────────────────────────────────
    with tab_hasil:
        if "u_hasil" not in st.session_state:
            st.warning("Belum ada hasil diagnosis. Silakan lakukan konsultasi terlebih dahulu.")
        else:
            hasil    = st.session_state["u_hasil"]
            fc_trace = st.session_state["u_fc_trace"]
            nama     = st.session_state["u_nama"]
            usia     = st.session_state["u_usia"]
            jk       = st.session_state["u_jk"]

            ranking      = sorted(hasil.items(), key=lambda x: x[1], reverse=True)
            top_kode, top_cf = ranking[0]
            top_rule     = RULES[top_kode]
            persen       = top_cf * 100
            label_kyk, warna_kyk = label_keyakinan(persen)

            st.markdown(f"""
            <div class="card card-blue">
                <b>👤 Pasien:</b> {nama} &nbsp;|&nbsp; 🎂 {usia} tahun &nbsp;|&nbsp; ⚧ {jk}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("## 🏆 Hasil Diagnosis")
            cm, cg = st.columns([1.4, 1])
            with cm:
                st.markdown(f"""
                <div class="card" style="border-left-color:{top_rule['warna']};padding:1.8rem;">
                    <div style="font-size:0.9rem;color:#7f8c8d;margin-bottom:0.3rem">DIAGNOSIS UTAMA</div>
                    <h2 style="color:{top_rule['warna']};margin:0">{top_rule['icon']} {top_rule['nama']}</h2>
                    <p style="color:#555;font-style:italic">{top_rule['latin']}</p>
                    <div style="font-size:1.5rem;font-weight:800;color:{warna_kyk};margin-top:0.5rem">
                        Tingkat Keyakinan: <span style="font-size:1.8rem">{label_kyk}</span>
                    </div>
                    <br>
                    <div class="note-box" style="margin:0">{top_rule['info']}</div>
                </div>
                """, unsafe_allow_html=True)
            with cg:
                fig_gauge = go.Figure(go.Indicator(
                    mode  = "gauge+number",
                    value = persen,
                    title = {"text": "Keyakinan Sistem (%)"},
                    gauge = {
                        "axis":  {"range": [0, 100]},
                        "bar":   {"color": top_rule["warna"]},
                        "steps": [{"range":[0,40],"color":"#fadbd8"},
                                  {"range":[40,70],"color":"#fdebd0"},
                                  {"range":[70,100],"color":"#d5f5e3"}],
                        "threshold": {"line":{"color":"red","width":3},
                                      "thickness":0.75,"value":70},
                    },
                    number={"suffix": "%", "font": {"size": 36}},
                ))
                fig_gauge.update_layout(height=260, margin=dict(t=40,b=0,l=20,r=20))
                st.plotly_chart(fig_gauge, use_container_width=True)

            st.markdown("### 📋 Ranking Semua Penyakit")
            medals = ["🥇","🥈","🥉","4️⃣"]
            for rank, (kode, cf) in enumerate(ranking, 1):
                r   = RULES[kode]
                lbl, warna = label_keyakinan(cf * 100)
                hl  = "font-weight:800;" if rank == 1 else ""
                st.markdown(f"""
                <div class="card" style="border-left-color:{r['warna']};padding:1rem 1.5rem;">
                    <span style="{hl}font-size:1.05rem">{medals[rank-1]} {r['icon']} {r['nama']}</span>
                    &nbsp;— <span style="color:{warna};font-weight:700">{lbl}</span>
                    &nbsp;(<b>{cf*100:.2f}%</b>)
                    &nbsp;<span style="color:#aaa;font-size:0.85rem">({r['latin']})</span>
                </div>
                """, unsafe_allow_html=True)

            # ── Trace Forward Chaining & CF lengkap ──
            st.markdown("---")
            st.markdown("### 🔍 Trace Forward Chaining + Perhitungan CF")
            st.markdown("""
            <div class="note-box">
            Berikut adalah alur penelusuran Forward Chaining dan detail perhitungan CF
            untuk setiap rule, sesuai dengan metode di dokumen.
            </div>
            """, unsafe_allow_html=True)

            for kode_p, rule in RULES.items():
                trace = fc_trace.get(kode_p, {})
                fired = trace.get("fired", False)
                cocok = trace.get("gejala_cocok", set())
                tidak = trace.get("gejala_tidak", set())
                cf_f  = trace.get("cf_final", 0.0)
                ktrace= trace.get("kombinasi_trace", [])

                card_cls = ("card-danger"  if kode_p == "P002" else
                            "card-warning" if kode_p == "P003" else
                            "card-info"    if kode_p == "P004" else "")
                status_html = (
                    "<span style='color:#1a6b3c;font-weight:700'>✅ TERPICU (fired)</span>"
                    if fired else
                    "<span style='color:#aaa'>⬜ Tidak Terpicu</span>"
                )

                with st.expander(f"{rule['icon']} {rule['nama']} ({kode_p}) — CF Akhir: {cf_f*100:.2f}%  {('✅' if fired else '⬜')}"):
                    st.markdown(f"**Status Rule:** {status_html}", unsafe_allow_html=True)

                    if cocok:
                        st.markdown("**Gejala cocok (dipakai hitung CF):**")
                        det = st.session_state["u_detail"].get(kode_p, [])
                        if det:
                            df_det = pd.DataFrame(det)
                            df_det.columns = ["Gejala", "CF User", "CF Pakar", "CF(H|E)"]
                            st.dataframe(df_det, hide_index=True, use_container_width=True)

                        if ktrace:
                            st.markdown("**Langkah kombinasi CF:**")
                            for step_k in ktrace:
                                st.markdown(f"""
                                <div class="fc-step">
                                    <span class="fc-step-header">Langkah {step_k['langkah']}</span><br>
                                    {step_k['rumus']}
                                </div>
                                """, unsafe_allow_html=True)
                            st.markdown(f"**CF Akhir {kode_p} = {cf_f:.4f} ({cf_f*100:.2f}%)**")

                    if tidak:
                        tidak_str = ", ".join([f"{g} ({GEJALA[g]['nama']})" for g in sorted(tidak)])
                        st.markdown(f"**Gejala dalam rule tidak dilaporkan:** {tidak_str}")

            # ── Gejala aktif & Saran ──
            st.markdown("---")
            st.markdown("### Gejala yang Dilaporkan")
            gejala_aktif = [GEJALA[k]["nama"] for k, v in st.session_state["u_user_cf"].items() if v > 0]
            if gejala_aktif:
                cols_g = st.columns(3)
                for i, g in enumerate(gejala_aktif):
                    cols_g[i % 3].markdown(f"- {g}")

            st.markdown("---")
            st.markdown("### 💊 Saran Tindakan")
            is_berat   = top_kode == "P002"
            card_class = "card-danger" if is_berat else "card-info"
            urgensi    = "⚠️ <b>SEGERA</b> cari pertolongan medis darurat!" if is_berat else "Segera periksakan diri ke dokter atau klinik terdekat."
            st.markdown(f"""
            <div class="card {card_class}">
                <h4>⚕️ Tindakan yang Disarankan</h4>
                <p>{urgensi}</p>
                <ol>
                    <li>Konsultasikan dengan <b>dokter atau tenaga medis</b> berdasarkan hasil ini.</li>
                    <li>Lakukan <b>pemeriksaan darah</b> (rapid test / mikroskopis) untuk konfirmasi.</li>
                    <li>Jangan konsumsi obat malaria tanpa resep dokter.</li>
                    <li>Istirahat cukup dan jaga asupan cairan.</li>
                </ol>
                <p style="color:#e74c3c;font-size:0.88rem">⚠️ Hasil ini hanya perkiraan awal.
                Diagnosis resmi hanya bisa ditegakkan oleh tenaga medis.</p>
            </div>
            """, unsafe_allow_html=True)

    # ── Tab: Informasi Malaria ───────────────────────────────
    with tab_info:
        st.markdown("## 🦠 Informasi Jenis-Jenis Malaria")
        cols = st.columns(2)
        for i, (kode_p, rule) in enumerate(RULES.items()):
            with cols[i % 2]:
                gejala_nama = [GEJALA[g]["nama"] for g in rule["gejala_cf"]]
                card_cls = ("card-danger"  if kode_p == "P002" else
                            "card-warning" if kode_p == "P003" else
                            "card-info"    if kode_p == "P004" else "")
                st.markdown(f"""
                <div class="card {card_cls}">
                    <h3>{rule['icon']} {rule['nama']}</h3>
                    <i style="color:#7f8c8d">{rule['latin']}</i>
                    <p style="margin-top:0.7rem">{rule['detail']}</p>
                    <b>Gejala dalam Rule:</b>
                    <ul>{''.join(f"<li>{g}</li>" for g in gejala_nama)}</ul>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 🛡️ Pencegahan Malaria")
        st.markdown("""
        <div class="card card-info">
        <ul>
            <li>🛏️ Gunakan kelambu berinsektisida saat tidur</li>
            <li>🦟 Pasang kawat nyamuk di pintu dan jendela</li>
            <li>💧 Kurangi genangan air di sekitar rumah</li>
            <li>👕 Kenakan pakaian lengan panjang saat keluar malam</li>
            <li>💊 Konsumsi obat anti-malaria profilaksis jika bepergian ke daerah endemis (atas saran dokter)</li>
            <li>🏥 Segera periksa ke dokter jika mengalami demam setelah bepergian ke daerah rawan malaria</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)


st.markdown("""
<div class="footer">
    🦟 Sistem Pakar Diagnosis Malaria &nbsp;|&nbsp;
    Forward Chaining + Certainty Factor (CF) &nbsp;|&nbsp;
    Dibuat untuk projek akhir sistem pakar &nbsp;|&nbsp;
    ⚕️ Bukan pengganti diagnosis dokter
</div>
""", unsafe_allow_html=True)