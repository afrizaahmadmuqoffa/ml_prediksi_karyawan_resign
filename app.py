import streamlit as st
import pandas as pd
import joblib

# ===== SETTING HALAMAN =====
st.set_page_config(
    page_title="Prediksi Resign Karyawan",
    layout="wide"
)

# ===== LOAD MATERIAL ICONS =====
st.markdown("""
<link href="https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
""", unsafe_allow_html=True)

# ===== CUSTOM CSS =====
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        color: #2C3E50;
        text-align: center;
        margin-bottom: 30px;
        font-weight: bold;
    }
    .sub-header {
        background-color: #f9f9f9;
        padding: 10px;
        border-radius: 8px;
        border-left: 5px solid #3498DB;
    }
    .result-card {
        background: rgba(0, 0, 0, 0.02);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid rgba(0, 0, 0, 0.08);
        margin-top: 20px;
    }


    .highlight {
        color: #e74c3c;
        font-weight: bold;
    }
    .safe {
        color: #27ae60;
        font-weight: bold;
    }
    .material-icons {
        vertical-align: middle;
        margin-right: 6px;
    }
</style>
""", unsafe_allow_html=True)

# ===== HEADER =====
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown(
        '<h1 class="main-title">'
        '<span class="material-icons">query_stats</span>'
        'Prediksi Resign Karyawan'
        '</h1>',
        unsafe_allow_html=True
    )
    st.write("---")

# ===== MODEL =====
st.sidebar.markdown(
    '<h3><span class="material-icons">tune</span> Pengaturan Model</h3>',
    unsafe_allow_html=True
)

model_choice = st.sidebar.selectbox(
    "Pilih Model ML:",
    ["Logistic Regression", "Random Forest"],
    index=0
)

@st.cache_resource
def load_model(choice):
    if choice == "Random Forest":
        return joblib.load("./models/rf_model.pkl")
    else:
        return joblib.load("./models/logreg_model.pkl")

model = load_model(model_choice)

# ===== INPUT FORM =====
with st.form(key="input_form"):
    st.subheader("Data Karyawan")

    col1, col2 = st.columns(2)

    with col1:
        tingkat_kepuasan = st.slider("Tingkat Kepuasan", 0.0, 1.0, 0.5, step=0.01)
        evaluasi_terakhir = st.slider("Evaluasi Terakhir", 0.0, 1.0, 0.5, step=0.01)
        jumlah_proyek = st.number_input("Jumlah Proyek", 1, 10, 3)
        kecelakaan_kerja = st.selectbox("Kecelakaan Kerja", [0, 1], format_func=lambda x: "Ya" if x == 1 else "Tidak")

    with col2:
        rata_rata_jam_bulan = st.number_input("Rata-rata Jam Kerja / Bulan", 80, 350, 160)
        waktu_spent = st.number_input("Tahun di Perusahaan", 1, 20, 3)
        promosi = st.selectbox("Promosi 5 Tahun Terakhir", [0, 1], format_func=lambda x: "Ya" if x == 1 else "Tidak")
        departemen = st.selectbox(
            "Departemen",
            ["sales", "technical", "support", "hr", "IT", "product_mng", "marketing", "RandD", "accounting"]
        )
        gaji = st.selectbox("Gaji", ["low", "medium", "high"])

    submit_button = st.form_submit_button(label="Prediksi")

# ===== PREDICTION =====
if submit_button:
    input_df = pd.DataFrame([{
        "tingkat_kepuasan": tingkat_kepuasan,
        "evaluasi_terakhir": evaluasi_terakhir,
        "jumlah_proyek": jumlah_proyek,
        "rata-rata_jam_bulan": rata_rata_jam_bulan,
        "waktu_spent_for_perusahaan": waktu_spent,
        "Kecelakaan_kerja": kecelakaan_kerja,
        "promosi_5tahun_terakhir": promosi,
        "Departemen": departemen,
        "gaji": gaji
    }])

    prob = model.predict_proba(input_df)[0][1]
    threshold = 0.4 if model_choice == "Random Forest" else 0.5
    pred = 1 if prob >= threshold else 0

    status_icon = "warning" if pred == 1 else "check_circle"
    status_class = "highlight" if pred == 1 else "safe"
    status_text = "RESIGN" if pred == 1 else "TETAP"

    st.subheader("Hasil Prediksi")

    colA, colB, colC = st.columns([1, 2, 1])
    with colB:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)

        st.markdown(
            f'<span class="material-icons">smart_toy</span> '
            f'<b>Model:</b> {model_choice}',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<span class="material-icons {status_class}">{status_icon}</span> '
            f'<span class="{status_class}">{status_text}</span>',
            unsafe_allow_html=True
        )

        st.write("Probabilitas Resign:")
        st.progress(float(prob))
        st.write(f"{round(prob * 100, 1)}%")

        st.markdown('</div>', unsafe_allow_html=True)
