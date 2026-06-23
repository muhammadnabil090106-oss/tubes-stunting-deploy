import streamlit as st
import pandas as pd
import pickle
import time
import os

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Deteksi Stunting Balita",
    page_icon="👶",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- CSS Styling (Aesthetics) ---
st.markdown("""
<style>
    /* Global Font & Background */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    html, body {
        font-family: 'Inter', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #fdfbfb 0%, #ebedee 100%);
    }

    /* Fix label & input text visibility */
    label, p, span, div {
        color: #2c3e50;
    }
    input[type="number"], input[type="text"] {
        color: #2c3e50 !important;
    }

    /* Main Container Card */
    .main-card {
        background-color: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.05);
        margin-bottom: 2rem;
    }

    /* Header Styling */
    h1 {
        color: #2c3e50;
        font-weight: 800 !important;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        color: #7f8c8d;
        text-align: center;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    /* Input Field Styling */
    div[data-baseweb="input"] > div {
        background-color: #f8f9fa;
        border-radius: 8px;
        border: 1px solid #e9ecef;
    }
    div[data-baseweb="select"] > div {
        background-color: #f8f9fa;
        border-radius: 8px;
        border: 1px solid #e9ecef;
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem 1rem;
        border-radius: 8px;
        border: none;
        box-shadow: 0 4px 15px rgba(118, 75, 162, 0.3);
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(118, 75, 162, 0.4);
    }

    /* Results Card */
    .result-card-0 { /* Normal */
        background: linear-gradient(135deg, #2ecc71 0%, #27ae60 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(46, 204, 113, 0.3);
        animation: fadeIn 0.5s ease-out;
    }
    .result-card-1 { /* Stunted */
        background: linear-gradient(135deg, #f1c40f 0%, #f39c12 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(241, 196, 15, 0.3);
        animation: fadeIn 0.5s ease-out;
    }
    .result-card-2 { /* Severely Stunted */
        background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(231, 76, 60, 0.3);
        animation: fadeIn 0.5s ease-out;
    }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
""", unsafe_allow_html=True)

# --- Load Model ---
@st.cache_resource
def load_model():
    with open('model_stunting.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

try:
    model = load_model()
except Exception as e:
    st.error("Gagal memuat model. Pastikan model_stunting.pkl tersedia.")
    st.stop()

# --- UI Layout ---
st.markdown("<h1>👶 Aplikasi Deteksi Dini Stunting</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-header'>Masukkan data pertumbuhan balita untuk memprediksi status stunting secara instan.</p>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["🩺 Deteksi Mandiri", "📊 Statistik Tahunan"])

with tab1:
    with st.container():
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Usia (Bulan)", min_value=0.0, max_value=60.0, value=24.0, step=1.0, help="Usia balita dalam satuan bulan (0-60)")
            height = st.number_input("Tinggi Badan (cm)", min_value=30.0, max_value=120.0, value=85.0, step=0.1, help="Tinggi/panjang badan balita dalam sentimeter")
            
        with col2:
            weight = st.number_input("Berat Badan (kg)", min_value=1.0, max_value=30.0, value=12.0, step=0.1, help="Berat badan balita dalam kilogram")
            gender_input = st.selectbox("Jenis Kelamin", options=["Laki-laki", "Perempuan"], help="Jenis kelamin balita")
            
        # Mapping inputs
        gender_m = True if gender_input == "Laki-laki" else False
        
        st.markdown("<br>", unsafe_allow_html=True)
        predict_btn = st.button("Analisis Status Stunting")

    # --- Prediction Logic ---
    if predict_btn:
        with st.spinner('Sedang memproses data...'):
            time.sleep(0.5) # Micro-animation feel
            
            # Buat dataframe untuk prediksi
            # Urutan fitur harus sama dengan saat training: ['Age (Month)', 'Weight', 'Height', 'Gender_M']
            input_data = pd.DataFrame({
                'Age (Month)': [age],
                'Weight': [weight],
                'Height': [height],
                'Gender_M': [gender_m]
            })
            
            print("Feature order:", model.feature_names_in_)
            print("Input prediction:\n", input_data)
            
            # Lakukan prediksi
            prediction = model.predict(input_data)[0]
            print("Prediction:", prediction)
            
            # Tampilkan Hasil
            st.markdown("<br>", unsafe_allow_html=True)
            
            if prediction == 0:
                st.markdown("""
                    <div class='result-card-0'>
                        <h2 style='color: white; margin:0;'>✨ NORMAL ✨</h2>
                        <p style='margin-top: 10px; font-size: 1.1rem;'>Pertumbuhan balita berada dalam batas wajar sesuai standar WHO.</p>
                    </div>
                """, unsafe_allow_html=True)
                st.balloons()
                
            elif prediction == 1:
                st.markdown("""
                    <div class='result-card-1'>
                        <h2 style='color: white; margin:0;'>⚠️ STUNTED (Pendek) ⚠️</h2>
                        <p style='margin-top: 10px; font-size: 1.1rem;'>Tinggi badan anak lebih pendek dari standar usianya. Disarankan untuk berkonsultasi dengan ahli gizi atau dokter anak.</p>
                    </div>
                """, unsafe_allow_html=True)
                
            elif prediction == 2:
                st.markdown("""
                    <div class='result-card-2'>
                        <h2 style='color: white; margin:0;'>🚨 SEVERELY STUNTED (Sangat Pendek) 🚨</h2>
                        <p style='margin-top: 10px; font-size: 1.1rem;'>Kondisi pertumbuhan sangat tertinggal. Segera lakukan penanganan medis dan perbaikan gizi intensif.</p>
                    </div>
                """, unsafe_allow_html=True)

with tab2:
    st.markdown("<h3 style='text-align:center; color:#2c3e50;'>Distribusi Tingkat Keparahan Stunting per Tahun</h3>", unsafe_allow_html=True)
    
    csv_file = "stunting_summary.csv"
    if os.path.exists(csv_file):
        df_summary = pd.read_csv(csv_file)
        
        # Format dataframe for native st.bar_chart
        # Index: Year, Columns: Status
        severity_map = {0: 'Normal', 1: 'Stunted', 2: 'Severely Stunted'}
        df_summary['Status'] = df_summary['Severity'].map(severity_map)
        
        # Pivot the dataframe
        pivot_df = df_summary.pivot(index='Year', columns='Status', values='Jumlah').fillna(0)
        
        # Ensure column order
        cols_ordered = []
        colors_ordered = []
        if 'Normal' in pivot_df.columns:
            cols_ordered.append('Normal')
            colors_ordered.append('#2ecc71') # Green
        if 'Stunted' in pivot_df.columns:
            cols_ordered.append('Stunted')
            colors_ordered.append('#f1c40f') # Yellow
        if 'Severely Stunted' in pivot_df.columns:
            cols_ordered.append('Severely Stunted')
            colors_ordered.append('#e74c3c') # Red
            
        pivot_df = pivot_df[cols_ordered]
        
        # Plot using Streamlit native bar chart
        st.bar_chart(pivot_df, color=colors_ordered, height=400)
        
        st.markdown("<p style='text-align:center; font-size:0.9rem; color:#7f8c8d;'>Data diambil dari sampel balita tahun 2021 hingga 2024.</p>", unsafe_allow_html=True)
    else:
        st.warning("Data statistik tidak ditemukan. Harap jalankan file generate_chart.py terlebih dahulu.")
