import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="24-Hour NIHSS Prediction for Stroke Thrombolysis",
    page_icon="🧠",
    layout="centered",
)
SCORE_NAME = "FLAGES"
MIN_ADM_NIHSS = 6 
# ══════════════════════════════════════════════════════════════════════════════
# LANGUAGE DICTIONARY
# ══════════════════════════════════════════════════════════════════════════════
LANGUAGES = {
    "en": {
        "title": "🧠 24-Hour NIHSS Prediction for Stroke Thrombolysis",
        "info": "Predicts 24-hour neurological outcome for acute ischemic stroke patients receiving IV thrombolysis.",
        "disclaimer": "Disclaimer: For research and clinical decision support only. Not a substitute for clinical judgment.",
        "nihss_section": "NIHSS Measurement",
        "adm_score": "Admission NIHSS Score",
        "adm_help": "Initial NIHSS score at presentation",
        "nihss_60": "NIHSS Score at 60 min Post-Thrombolysis",
        "nihss_60_help": "NIHSS score measured 60 minutes after thrombolysis",
        "veni_achieved": "Very Early Neurological Improvement Achieved · Improvement ≥ 4 points → Score 0 pts",
        "failed_veni": "Failed Very Early Neurological Improvement · Improvement < 4 points → Score 7 pts",
        "deterioration": "Neurological Deterioration Detected → Score 7 pts",
        "clinical_section": "Clinical Indicators",
        "age_label": "Age > 50 years",
        "age_pts": "+3 pts",
        # "af_label": "Atrial Fibrillation",
        # "af_pts": "+1 pt",
        "glucose_label": "Glucose ≥ 200 mg/dL",
        "glucose_pts": "+1 pt",
        "eic_label": "Early Ischemic Change on CT / MRI",
        "eic_pts": "+1 pt",
        "predict_btn": "Predict",
        "total_score": f"Total {SCORE_NAME} Score",
        "cutoff_info": "Cutoff ≥ 7 · Maximum 15 pts",
        "result_section": "Prediction Result",
        "poor_outcome": "Poor 24-Hour Neurological Outcome",
        "good_outcome": "Lower Probability of Failed 24-Hour Improvement",
        "poor_desc": "No significant neurological improvement is predicted at 24 hours. Urgent neuroimaging to check for bleeding or persistent vessel blockages.
Rescue endovascular therapy (EVT) may be considered.",
        "good_desc": "The probability of failed neurological improvement at 24 hours is lower, but still about half. Continue close post-thrombolysis monitoring.",
        "high_risk": "High Risk",
        "low_risk": "Lower Risk",
        "predicted_risk": "Post-test Probability",
        "prediction": "Prediction",
        "action": "Action",
        "poor_label": "Poor outcome",
        "good_label": "Good outcome",
        "escalate": "Escalate care",
        "monitor": "Continue monitoring",
        "score_label": f"{SCORE_NAME} Score",
        "sensitivity": "Sensitivity",
        "specificity": "Specificity",
        "footer": "Developed for research purposes | Data based on published clinical studies",
        # "urgent_action": "🚨 URGENT ACTION REQUIRED",
        "urgent_neuroimaging": "Urgent neuroimaging to check for bleeding or persistent vessel blockages",
        "rescue_evt": "Rescue endovascular therapy (EVT) may be considered",
        "action_plan": "Recommended Action Plan",
        "not_applicable_title": f"{SCORE_NAME} Score Not Applicable",
        "not_applicable_desc": f"The {SCORE_NAME} score is only calculated for patients with an Admission NIHSS Score ≥ {MIN_ADM_NIHSS}. This patient's admission NIHSS is below the applicable threshold, so no score or prediction is generated.",
        "leu_label": "Leucocyte count ≥ 10,000 /µL",
        "leu_pts": "+1 pt",
        "sbp_label": "Systolic Blood Pressure ≥ 140 mmHg",
        "sbp_pts": "+2 pts",
    },
    "id": {
        "title": "🧠 Prediksi NIHSS 24 Jam untuk Trombolisis Stroke",
        "info": "Memprediksi hasil neurologis 24 jam untuk pasien stroke iskemik akut yang menerima trombolisis intravena.",
        "disclaimer": "Peringatan: Untuk penelitian dan pendukung keputusan klinis saja. Bukan pengganti penilaian klinis.",
        "nihss_section": "Pengukuran NIHSS",
        "adm_score": "Skor NIHSS Saat Masuk",
        "adm_help": "Skor NIHSS awal saat presentasi",
        "nihss_60": "Skor NIHSS 60 menit Pasca-Trombolisis",
        "nihss_60_help": "Skor NIHSS diukur 60 menit setelah trombolisis",
        "veni_achieved": "VENI Tercapai · Perbaikan ≥ 4 poin → Skor 0 pts",
        "failed_veni": "VENI Gagal · Perbaikan < 4 poin → Skor 7 pts",
        "deterioration": "Deteriorasi Neurologis Terdeteksi → Skor 7 pts",
        "clinical_section": "Indikator Klinis",
        "age_label": "Usia > 50 tahun",
        "age_pts": "+3 poin",
        # "af_label": "Fibrilasi Atrium",
        # "af_pts": "+1 poin",
        "glucose_label": "Glukosa ≥ 200 mg/dL",
        "glucose_pts": "+1 poin",
        "eic_label": "Perubahan Iskemik Dini pada CT / MRI",
        "eic_pts": "+1 poin",
        "predict_btn": "Prediksi",
        "total_score": f"Total Skor {SCORE_NAME}",
        "cutoff_info": "Cutoff ≥ 7 · Maksimum 15 poin",
        "result_section": "Hasil Prediksi",
        "poor_outcome": "Hasil Neurologis Buruk 24 Jam",
        "good_outcome": "Probabilitas Lebih Rendah untuk Gagal Membaik pada 24 Jam",
        "poor_desc": "Diperkirakan tidak ada perbaikan neurologis yang bermakna dalam 24 jam. Lakukan pencitraan saraf segera untuk memeriksa adanya perdarahan atau sumbatan pembuluh darah yang menetap.
Terapi endovaskular penyelamatan (rescue EVT) dapat dipertimbangkan.",
        "good_desc": "Probabilitas gagal membaik secara neurologis pada 24 jam lebih rendah, namun masih sekitar separuh. Lanjutkan pemantauan ketat pasca-trombolisis.",
        "high_risk": "Risiko Tinggi",
        "low_risk": "Risiko Lebih Rendah",
        "predicted_risk": "Probabilitas Post-test",
        "interpretation": "Interpretasi",
        "prediction": "Prediksi",
        "action": "Tindakan",
        "poor_label": "Hasil buruk",
        "good_label": "Hasil baik",
        "escalate": "Tingkatkan perawatan",
        "monitor": "Lanjutkan pemantauan",
        "score_label": f"Skor {SCORE_NAME}",
        "sensitivity": "Sensitivitas",
        "specificity": "Spesifisitas",
        "footer": "Dikembangkan untuk tujuan penelitian | Data berdasarkan studi klinis yang dipublikasikan",
        # "urgent_action": "🚨 TINDAKAN URGENT DIPERLUKAN",
        "urgent_neuroimaging": "Pencitraan neuro segera untuk memeriksa perdarahan atau sumbatan pembuluh darah yang menetap",
        "rescue_evt": "Rescue EVT dapat dipertimbangkan",
        "action_plan": "Rencana Tindakan yang Direkomendasikan",
        "not_applicable_title": f"Skor {SCORE_NAME} Tidak Berlaku",
        "not_applicable_desc": f"Skor {SCORE_NAME} hanya dihitung untuk pasien dengan Skor NIHSS Saat Masuk ≥ {MIN_ADM_NIHSS}. Skor NIHSS saat masuk pasien ini berada di bawah ambang batas yang berlaku, sehingga skor dan prediksi tidak dihasilkan.",
        "leu_label": "Jumlah Leukosit ≥ 10.000 /µL",
        "leu_pts": "+1 poin",
        "sbp_label": "Tekanan Darah Sistolik ≥ 140 mmHg",
        "sbp_pts": "+2 poin",
    }
}

# ══════════════════════════════════════════════════════════════════════════════
# LANGUAGE SELECTOR
# ══════════════════════════════════════════════════════════════════════════════
if "lang" not in st.session_state:
    st.session_state.lang = "en"

lang = st.sidebar.selectbox(
    "Language / Bahasa",
    options=["English", "Bahasa Indonesia"],
    index=0 if st.session_state.lang == "en" else 1
)
st.session_state.lang = "id" if lang == "Bahasa Indonesia" else "en"
L = LANGUAGES[st.session_state.lang]

# ══════════════════════════════════════════════════════════════════════════════
# CSS - FLAT / MINIMAL STYLE (matches reference design)
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&display=swap');

:root {
    --navy:      #171e2e;
    --label:     #4c5bd4;
    --field-bg:  #eef1f5;
    --field-txt: #374151;
    --line:      #e5e7eb;
    --red:       #f44a5a;
    --red-dark:  #e8394a;
    --ink-500:   #6b7280;
    --ink-400:   #9ca3af;
    --good:      #16a34a;
    --good-bg:   #f0fdf4;
    --good-line: #86efac;
    --poor:      #dc2626;
    --poor-bg:   #fef2f2;
    --poor-line: #fca5a5;
    --orange:    #f59e0b;
    --orange-bg: #fffbeb;
    --orange-line: #fcd34d;
}

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background: #ffffff !important;
    color: var(--navy) !important;
}
.main { background: transparent !important; }
.block-container {
    padding: 2rem 1.25rem 4rem 1.25rem !important;
    max-width: 780px !important;
}

/* ── Number input — flat pill with visible steppers ── */
div[data-testid="stNumberInput"] {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
}
div[data-testid="stNumberInput"] label[data-testid="stWidgetLabel"] {
    background: transparent !important;
    padding: 0 !important;
    margin: 0 0 0.4rem 0 !important;
}
div[data-testid="stNumberInput"] > div {
    background: var(--field-bg) !important;
    border-radius: 12px !important;
    border: none !important;
    overflow: hidden;
}
div[data-testid="stNumberInput"] input {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: var(--field-txt) !important;
    font-size: 0.95rem !important;
    font-weight: 500 !important;
    padding: 0.75rem 0.9rem !important;
}
div[data-testid="stNumberInput"] input:focus {
    outline: none !important;
    box-shadow: inset 0 0 0 1.5px var(--label) !important;
}
button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {
    background: transparent !important;
    border: none !important;
    color: var(--navy) !important;
    font-weight: 700 !important;
    opacity: 0.75;
}
button[data-testid="stNumberInputStepDown"]:hover,
button[data-testid="stNumberInputStepUp"]:hover {
    opacity: 1;
    background: rgba(0,0,0,0.04) !important;
}

/* ── Select box — same flat pill treatment ── */
div[data-testid="stSelectbox"] > div > div {
    background: var(--field-bg) !important;
    border: none !important;
    border-radius: 12px !important;
    color: var(--field-txt) !important;
    box-shadow: none !important;
}
div[data-testid="stSelectbox"] input { color: var(--field-txt) !important; }

/* ── Widget labels ── */
label[data-testid="stWidgetLabel"] p {
    color: var(--label) !important;
    font-size: 0.85rem !important;
    font-weight: 600 !important;
    margin-bottom: 0.3rem !important;
}

/* ── Checkbox ── */
.stCheckbox { margin-bottom: 0.4rem !important; }
.stCheckbox label { display: flex !important; align-items: center !important; gap: 0.5rem !important; }
.stCheckbox label p { color: var(--field-txt) !important; font-weight: 500 !important; }
.stCheckbox input[type="checkbox"] {
    width: 18px !important;
    height: 18px !important;
    border-radius: 5px !important;
    border: 1.5px solid #cbd2dc !important;
}
.stCheckbox input[type="checkbox"]:checked {
    background-color: var(--label) !important;
    border-color: var(--label) !important;
}

/* ── Primary button — flat red, full width ── */
div.stButton > button {
    width: 100% !important;
    background: var(--red) !important;
    color: #ffffff !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 0.95rem 1.5rem !important;
    letter-spacing: 0.01em !important;
    cursor: pointer !important;
    box-shadow: none !important;
    transition: background 0.15s ease !important;
}
div.stButton > button:hover { background: var(--red-dark) !important; }
div.stButton > button:active { background: var(--red-dark) !important; }

::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #f7f8fa; }
::-webkit-scrollbar-thumb { background: #d7dce3; border-radius: 10px; }

/* ═════════════════════════════════
   PAGE HEADER
════════════════════════════════ */
.page-title {
    font-size: clamp(1.5rem, 4.5vw, 1.9rem);
    font-weight: 800;
    color: var(--navy);
    letter-spacing: -0.01em;
    margin-bottom: 0.35rem;
}
.page-sub {
    font-size: 0.85rem;
    color: var(--ink-500);
    margin-bottom: 1.1rem;
}
.alert {
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    border-radius: 10px;
    padding: 0.7rem 1rem;
    font-size: 0.8rem;
    font-weight: 500;
    margin-bottom: 0.55rem;
    line-height: 1.5;
    border: 1px solid var(--line);
    background: #fafbfc;
    color: #4b5563;
}
.alert-warning { border-color: #fde68a; background: #fffbeb; color: #92400e; }
.alert-icon { font-size: 1rem; margin-top: 1px; flex-shrink: 0; }

/* ═════════════════════════════════
   SECTION — title outside, plain card below
════════════════════════════════ */
.sect { margin-top: 2rem; margin-bottom: 0.9rem; }
.sect-title {
    font-size: 1.4rem;
    font-weight: 800;
    color: var(--navy);
    letter-spacing: -0.01em;
}
.scard {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 1.4rem 1.5rem 1.5rem 1.5rem;
    margin-bottom: 0.5rem;
}

/* Delta result strip */
.delta-strip {
    border-radius: 12px;
    padding: 0.85rem 1.1rem;
    margin-top: 1.1rem;
    display: flex;
    align-items: center;
    gap: 1.1rem;
    border: 1px solid var(--line);
    background: var(--field-bg);
}
.delta-big   { font-size: 2rem; font-weight: 800; line-height: 1; min-width: 60px; text-align: center; flex-shrink: 0; }
.delta-right { flex: 1; min-width: 0; }
.delta-tag   { font-size: 0.65rem; color: var(--ink-500); margin-bottom: 3px; text-transform: uppercase; letter-spacing: 0.06em; font-weight: 600; }
.delta-msg   { font-size: 0.85rem; font-weight: 600; }

/* Checkbox item row (flat) */
.chk-item {
    background: #ffffff;
    border: 1.5px solid var(--line);
    border-radius: 10px;
    padding: 0.7rem 0.95rem;
    margin-bottom: 0.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
}
.chk-item-active { background: #e0e4fb; border-color: var(--label); }
.chk-label  { font-size: 0.86rem; font-weight: 500; color: var(--field-txt); }
.chk-pts    { font-size: 0.72rem; font-weight: 700; color: var(--ink-500);
              background: #f3f4f6; border-radius: 999px;
              padding: 3px 11px; border: 1px solid var(--line); white-space: nowrap; }
.chk-pts-active { color: #ffffff; background: var(--label); border-color: var(--label); }

/* Total score band — flat */
.total-band {
    background: var(--navy);
    border-radius: 14px;
    padding: 1.2rem 1.6rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
}
.total-band-na { background: #4b5563; }
.tb-left  { display: flex; flex-direction: column; gap: 3px; }
.tb-label { font-size: 0.68rem; font-weight: 700; color: rgba(255,255,255,0.85);
            letter-spacing: 0.1em; text-transform: uppercase; }
.tb-sub   { font-size: 0.72rem; color: rgba(255,255,255,0.6); }
.tb-num   { font-size: 2.7rem; font-weight: 800; color: #ffffff; line-height: 1; }
.tb-denom { font-size: 1.05rem; font-weight: 400; color: rgba(255,255,255,0.5); margin-left: 3px; }

/* Result card — flat */
.res-card {
    border-radius: 16px;
    padding: 1.5rem 1.6rem;
    margin-bottom: 0.5rem;
    border: 1px solid var(--line);
}
.res-poor { background: var(--poor-bg); border-color: var(--poor-line); }
.res-good { background: var(--good-bg); border-color: var(--good-line); }
.res-grid { display: flex; gap: 1.7rem; align-items: flex-start; flex-wrap: wrap; }
.res-left  { min-width: 110px; }
.res-right { flex: 1; min-width: 220px; }
.res-pct-label { font-size: 0.68rem; font-weight: 600; color: var(--ink-500);
                 letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 4px; }
.res-pct  { font-size: 2.4rem; font-weight: 800; line-height: 1; }
.res-poor .res-pct { color: var(--poor); }
.res-good .res-pct { color: var(--good); }
.res-risk-tag { font-size: 0.7rem; font-weight: 600; margin-top: 8px;
                padding: 4px 12px; border-radius: 999px; display: inline-block; }
.res-poor .res-risk-tag { background: #fecaca; color: #991b1b; }
.res-good .res-risk-tag { background: #bbf7d0; color: #14532d; }
.res-title { font-size: 1.05rem; font-weight: 700; margin-bottom: 6px; }
.res-poor .res-title { color: #991b1b; }
.res-good .res-title { color: #14532d; }
.res-mid { background: var(--orange-bg); border-color: var(--orange-line); }
.res-mid .res-pct { color: #b45309; }
.res-mid .res-risk-tag { background: #fde68a; color: #78350f; }
.res-mid .res-title { color: #78350f; }
.res-desc { font-size: 0.82rem; color: #4b5563; margin-bottom: 0.9rem; line-height: 1.5; }

.pbar-wrap  { background: #e5e7eb; border-radius: 999px; height: 8px; overflow: hidden; margin-bottom: 0.4rem; }
.pbar-fill  { height: 8px; border-radius: 999px; transition: width 0.8s ease; }
.pbar-ticks { display: flex; justify-content: space-between; font-size: 0.6rem; color: var(--ink-400); font-weight: 500; }

.stat-grid { display: grid; grid-template-columns: 1fr; gap: 0.6rem; margin-top: 1.1rem; }
.stat-box  { background: #ffffff; border-radius: 10px; padding: 0.55rem 0.6rem;
             border: 1px solid var(--line); text-align: center; }
.stat-val  { font-size: 1rem; font-weight: 700; color: var(--navy); }
.stat-lbl  { font-size: 0.6rem; color: var(--ink-400); font-weight: 500; margin-top: 2px; }

.interp-section { margin-top: 1.2rem; padding-top: 1rem; border-top: 1px solid rgba(0,0,0,0.06); }
.interp-heading { font-size: 0.66rem; font-weight: 700; color: var(--ink-500);
                   letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 0.5rem; }
.interp-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 0.55rem; }
.interp-item { background: #ffffff; padding: 0.55rem 0.75rem; border-radius: 9px;
               border: 1px solid var(--line); display: flex; align-items: center; gap: 0.5rem; }
.interp-item .dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.dot-green { background: var(--good); }
.dot-red   { background: var(--poor); }
.interp-item .label { font-size: 0.75rem; color: #4b5563; }
.interp-item .value { font-size: 0.75rem; font-weight: 700; color: var(--navy); }

/* Not-applicable card */
.na-card {
    background: #f3f4f6;
    border: 1px solid var(--line);
    border-radius: 16px;
    padding: 1.3rem 1.5rem;
    margin-bottom: 0.5rem;
}
.na-title { font-size: 1rem; font-weight: 700; color: var(--navy); margin-bottom: 0.4rem; }
.na-desc { font-size: 0.82rem; color: #4b5563; line-height: 1.5; }

/* Urgent Action Card */
.urgent-card {
    background: #fff7ed;
    border: 2px solid #f97316;
    border-radius: 16px;
    padding: 1.2rem 1.4rem;
    margin-top: 1.5rem;
}
.urgent-title {
    font-size: 1rem;
    font-weight: 800;
    color: #9a3412;
    margin-bottom: 0.7rem;
}
.urgent-item {
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    padding: 0.5rem 0;
    font-size: 0.85rem;
    color: #4b5563;
    border-bottom: 1px solid #fed7aa;
}
.urgent-item:last-child { border-bottom: none; }
.urgent-icon { font-size: 1.1rem; margin-top: 1px; flex-shrink: 0; }
.urgent-item strong { color: #78350f; }

.footer {
    text-align: center;
    font-size: 0.7rem;
    color: var(--ink-400);
    margin-top: 2.5rem;
    padding: 1.4rem 0.5rem;
    border-top: 1px solid var(--line);
    line-height: 1.9;
}
.footer a { color: var(--label); text-decoration: none; }
.footer a:hover { text-decoration: underline; }

/* ═════════════════════════════════
   MOBILE
════════════════════════════════ */
@media (max-width: 640px) {
    .block-container { padding: 1.4rem 0.9rem 3rem 0.9rem !important; }
    .scard { padding: 1.1rem 1rem 1.2rem 1rem; }
    .res-grid { flex-direction: column; gap: 1rem; }
    .interp-grid { grid-template-columns: 1fr; }
    .total-band { flex-direction: column; align-items: flex-start; gap: 0.7rem; }
    .tb-num { font-size: 2.2rem; }
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# Probabilitas kondisional gagal membaik neurologis pada 24 jam:
# Skor >= 7 -> 83%
# Skor < 7  -> 48%
# ══════════════════════════════════════════════════════════════════════════════
if "predicted" not in st.session_state:
    st.session_state.predicted = False

# ══════════════════════════════════════════════════════════════════════════════
# PAGE HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div class="page-title">{L['title']}</div>
<div class="alert">
    <span class="alert-icon">ℹ️</span>
    <div>{L['info']}</div>
</div>
<div class="alert alert-warning">
    <span class="alert-icon">⚠️</span>
    <div><strong>{L['disclaimer']}</strong></div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — NIHSS MEASUREMENT
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f'<div class="sect"><div class="sect-title">{L["nihss_section"]}</div></div>', unsafe_allow_html=True)

c1, c2 = st.columns(2, gap="large")
with c1:
    nihss_adm = st.number_input(L["adm_score"], min_value=0, max_value=42, value=10, step=1,
                                 help=L["adm_help"])
with c2:
    nihss_60 = st.number_input(L["nihss_60"], min_value=0, max_value=42, value=8, step=1,
                                help=L["nihss_60_help"])

# ══════════════════════════════════════════════════════════════════════════════
# FIX: Applicability gate
# The score is only computed when Admission NIHSS >= MIN_ADM_NIHSS.
# Below that threshold, no score/prediction is calculated.
# ══════════════════════════════════════════════════════════════════════════════
score_applicable = nihss_adm >= MIN_ADM_NIHSS

delta = nihss_adm - nihss_60
failed_veni = delta < 4
veni_score = 7 if failed_veni else 0  # 7 pts if failed VENI, 0 if achieved

if delta >= 4:
    dc, dbg, dborder, d_icon, d_msg = "#059669", "#ecfdf5", "#86efac", "✅", L["veni_achieved"]
elif delta >= 0:
    dc, dbg, dborder, d_icon, d_msg = "#dc2626", "#fef2f2", "#fca5a5", "❌", L["failed_veni"]
else:
    dc, dbg, dborder, d_icon, d_msg = "#d97706", "#fffbeb", "#fde68a", "⚠️", L["deterioration"]

st.markdown(f"""
<div class="delta-strip" style="background:{dbg};border-color:{dborder};">
    <div class="delta-big" style="color:{dc}">{"↓" if delta >= 0 else "↑"}{abs(delta)}</div>
    <div class="delta-right">
        <div class="delta-tag">Δ NIHSS · Admission vs 60 min Post-Thrombolysis</div>
        <div class="delta-msg" style="color:{dc}">{d_icon} {d_msg}</div>
        <div style="font-size:0.75rem;color:var(--ink-500);margin-top:0.2rem;">
            Very Early Neurological Improvement Score: <strong>{veni_score}</strong> pts
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — CLINICAL INDICATORS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f'<div class="sect"><div class="sect-title">{L["clinical_section"]}</div></div>', unsafe_allow_html=True)

# --- Kartu indikator: checkbox asli yang digaya jadi kartu, seluruh kotak bisa diklik ---
indicator_defs = [
    ("age", "age_label",     "age_pts"),
    ("leu", "leu_label",     "leu_pts"),
    ("glc", "glucose_label", "glucose_pts"),
    ("eic", "eic_label",     "eic_pts"),
    ("sbp", "sbp_label",     "sbp_pts"),
]

card_css = ""
for k, _, p in indicator_defs:
    card_css += f'''
.st-key-{k}, .st-key-{k} > div, .st-key-{k} [data-testid="stCheckbox"] {{ width:100% !important; max-width:100% !important; }}
.st-key-{k} label {{ display:flex !important; align-items:center !important; width:100% !important; box-sizing:border-box;
  background:#fff; border:1.5px solid var(--line); border-radius:10px; padding:0.75rem 1rem !important; margin:0 !important;
  cursor:pointer; transition:background .15s, border-color .15s; }}
.st-key-{k} label:hover {{ border-color:var(--label); }}
.st-key-{k} label::after {{ content:"{L[p]}"; margin-left:auto; font-size:.72rem; font-weight:700; color:var(--ink-500);
  background:#f3f4f6; border:1px solid var(--line); border-radius:999px; padding:3px 11px; white-space:nowrap; }}
.st-key-{k}:has(input:checked) label {{ background:#e0e4fb; border-color:var(--label); }}
.st-key-{k}:has(input:checked) label::after {{ color:#fff; background:var(--label); border-color:var(--label); }}
'''
st.markdown(f"<style>{card_css}</style>", unsafe_allow_html=True)

age_gt50   = st.checkbox(L["age_label"],     key="age")
leu_hi     = st.checkbox(L["leu_label"],     key="leu")
glucose_hi = st.checkbox(L["glucose_label"], key="glc")
early_isch = st.checkbox(L["eic_label"],     key="eic")
sbp_hi     = st.checkbox(L["sbp_label"],     key="sbp")

st.markdown("<div style='margin-top:1.2rem;'>", unsafe_allow_html=True)
predict_clicked = st.button(L["predict_btn"], use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# COMPUTE
# ══════════════════════════════════════════════════════════════════════════════
s_age = 3 if age_gt50 else 0
s_leu = 1 if leu_hi else 0
s_glc = 1 if glucose_hi else 0
s_eic = 1 if early_isch else 0
s_sbp = 2 if sbp_hi else 0

if score_applicable:
    total = veni_score + s_age + s_leu + s_glc + s_eic + s_sbp
    risk_pct = 0.83 if total >= 7 else 0.48
    poor_out = total >= 7
else:
    total = None
    risk_pct = None
    poor_out = None

if predict_clicked:
    st.session_state.predicted = True

# ── Total band ─────────────────────────────────────────────────────────────────
if score_applicable:
    st.markdown(f"""
    <div class="total-band">
        <div class="tb-left">
            <div class="tb-label">{L["total_score"]}</div>
            <div class="tb-sub">{L["cutoff_info"]}</div>
        </div>
        <div>
            <span class="tb-num">{total}</span>
            <span class="tb-denom">/15</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class="total-band total-band-na">
        <div class="tb-left">
            <div class="tb-label">{L["total_score"]}</div>
            <div class="tb-sub">{L["cutoff_info"]}</div>
        </div>
        <div>
            <span class="tb-num" style="font-size:1.4rem;">N/A</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — PREDICTION RESULT
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.predicted:
    st.markdown(f'<div class="sect"><div class="sect-title">{L["result_section"]}</div></div>', unsafe_allow_html=True)

    if not score_applicable:
        st.markdown(f"""
        <div class="na-card">
            <div class="na-title">ℹ️ {L["not_applicable_title"]}</div>
            <div class="na-desc">{L["not_applicable_desc"]}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        if poor_out:
            res_cls, bar_color, emoji = "res-card res-poor", "#ef4444", "⚠️"
        else:
            res_cls, bar_color, emoji = "res-card res-mid", "#f59e0b", "ℹ️"
        out_title = L["poor_outcome"] if poor_out else L["good_outcome"]
        out_desc = L["poor_desc"] if poor_out else L["good_desc"]
        risk_tag = L["high_risk"] if poor_out else L["low_risk"]

        st.markdown(f"""
        <div class="{res_cls}">
            <div class="res-grid">
                <div class="res-left">
                    <div class="res-pct-label">{L["predicted_risk"]}</div>
                    <div class="res-pct">{risk_pct:.1%}</div>
                    <div class="res-risk-tag">{risk_tag}</div>
                </div>
                <div class="res-right">
                    <div class="res-title">{emoji} {out_title}</div>
                    <div class="res-desc">{out_desc}</div>
                    <div class="pbar-wrap">
                        <div class="pbar-fill" style="width:{risk_pct*100:.0f}%;background:{bar_color};"></div>
                    </div>
                    <div class="pbar-ticks"><span>0%</span><span>25%</span><span>50%</span><span>75%</span><span>100%</span></div>
                </div>
            </div>
            <div class="stat-grid">
                <div class="stat-box"><div class="stat-val">{total}/15</div><div class="stat-lbl">{L["score_label"]}</div></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f"""
<div class="footer">
    {L["footer"]}
</div>
""", unsafe_allow_html=True)
