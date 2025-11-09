import streamlit as st
import pandas as pd
import os
import locale
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler

# Force locale settings untuk konsistensi format angka di semua sistem
try:
    locale.setlocale(locale.LC_ALL, 'C')
except:
    pass

# Konfigurasi pandas untuk tidak menggunakan locale formatting
pd.set_option('display.float_format', lambda x: f'{x:.2f}' if x % 1 != 0 else f'{int(x)}')

# Import semua model
from models.des_model import run_des
from models.des_pso_model import run_des_pso
from models.svr_model import run_svr
from models.svr_pso_model import run_svr_pso

# Fungsi untuk format angka Indonesia
def format_number_id(number, decimals=2):
    """
    Format angka dengan format Indonesia:
    - Titik (.) sebagai pemisah ribuan
    - Koma (,) sebagai pemisah desimal
    
    Example: 12340.16 -> "12.340,16"
    """
    if pd.isna(number):
        return "-"
    
    # Format dengan pemisah ribuan koma dan desimal titik (format default Python)
    if decimals == 0:
        formatted = f"{number:,.0f}"
    else:
        formatted = f"{number:,.{decimals}f}"
    
    # Tukar koma dengan titik dan titik dengan koma untuk format Indonesia
    formatted = formatted.replace(",", "TEMP").replace(".", ",").replace("TEMP", ".")
    
    return formatted

# Fungsi untuk format dataframe secara konsisten
def format_dataframe_display(df):
    """
    Format dataframe agar konsisten di semua sistem:
    - Tahun: tanpa pemisah ribuan
    - Angka ribuan: tanpa pemisah
    - Desimal: menggunakan titik dengan 2 digit
    """
    display_df = df.copy()
    
    # Format kolom Tahun (convert ke string untuk menghindari format locale)
    for col in ['Tahun', 'tahun']:
        if col in display_df.columns:
            try:
                display_df[col] = display_df[col].astype(int).astype(str)
            except:
                pass
    
    # Format kolom numerik lainnya
    numeric_cols = display_df.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        if col not in ['Tahun', 'tahun']:
            try:
                # Cek apakah ada nilai desimal
                if (display_df[col].notna() & (display_df[col] % 1 != 0)).any():
                    # Format dengan 2 desimal tanpa pemisah ribuan
                    display_df[col] = display_df[col].apply(
                        lambda x: '{:.2f}'.format(float(x)) if pd.notna(x) else x
                    )
                else:
                    # Format sebagai integer tanpa pemisah ribuan
                    display_df[col] = display_df[col].apply(
                        lambda x: '{:.0f}'.format(float(x)) if pd.notna(x) else x
                    )
            except:
                pass
    
    return display_df

# --- Konfigurasi halaman ---
st.set_page_config(
    page_title="Prediksi Hasil Panen Padi di Madura",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# === Load CSS dari file eksternal ===
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css_content = f.read()
            st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
    else:
        st.warning("⚠️ File CSS tidak ditemukan!")

load_css()

# === HEADER ===
st.markdown("""
<div class="title-container">
    <h1 class="title-text">🌾 Prediksi Hasil Panen Padi di Madura</h1>
    <p class="title-subtitle">Smart Agriculture with Data Science</p>
</div>
""", unsafe_allow_html=True)

# === LOGO ===
logo_path = os.path.join(os.path.dirname(__file__), "assets", "logo_madura.png")
if os.path.exists(logo_path):
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.markdown('<div class="logo-container">', unsafe_allow_html=True)
        st.image(logo_path, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# === SIDEBAR NAVIGASI ===
st.sidebar.title("📋 Navigasi")
menu = [
    "🏠 Beranda",
    "📤 Upload Data",
    "🔧 Imputasi Missing Value",
    "✂️ Split Data",
    "🤖 Model Prediksi",
    "📊 Hasil Prediksi",
    "🎯 Prediksi Manual"
]
selected = st.sidebar.radio("Pilih tahap:", menu)

# === ANIMASI & KONTAINER SETIAP BAGIAN ===
if selected == "🏠 Beranda":
    st.markdown("""
    <div class="welcome-section">
        <div style="text-align:center;">
            <h2 style="color:#2e7d32; font-size:2.5rem; font-weight:800; margin-bottom:20px;">
                🌱 Selamat Datang di Sistem Prediksi Panen Padi
            </h2>
            <p style="font-size:1.2rem; line-height:2; color:#33691e; margin:25px auto; max-width:850px;">
                Aplikasi ini membantu memprediksi hasil panen dari <b style="color:#4caf50;">empat kabupaten</b> di Pulau Madura:
                <span style="color:#66bb6a; font-weight:700; font-size:1.25rem;">Bangkalan, Sampang, Pamekasan, dan Sumenep</span> 🏝️
            </p>
            <p style="font-size:1.05rem; line-height:2; color:#558b2f; margin:20px auto; max-width:750px;">
                Menggunakan teknologi <b style="color:#7cb342;">Machine Learning</b> dan <b style="color:#8bc34a;">Time Series Analysis</b> untuk memberikan 
                prediksi yang akurat dan membantu petani dalam pengambilan keputusan. 📊✨
            </p>
            <div style="margin:30px 0; padding:25px; background:linear-gradient(135deg, #c8e6c9 0%, #a5d6a7 100%); 
                        border-radius:20px; border-left:6px solid #4caf50; box-shadow: 0 6px 20px rgba(76, 175, 80, 0.3);">
                <p style="font-size:1.15rem; color:#1b5e20; font-style:italic; margin:0; font-weight:600;">
                    💡 <b>Visi:</b> Masa depan pertanian yang cerdas dengan memanfaatkan kekuatan data dan teknologi! 🚀
                </p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Model cards dengan design menarik
    st.markdown("### 🎯 Model Prediksi yang Tersedia")
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="model-card" style="min-height:280px; display:flex; flex-direction:column;">
            <h4 style="color:#4caf50; font-size:1.4rem; margin-bottom:18px; font-weight:800;">
                🔵 DES (Double Exponential Smoothing)
            </h4>
            <p style="color:#33691e; line-height:2; font-size:1rem; font-weight:500; flex-grow:1;">
                <b style="color:#66bb6a;">Keunggulan:</b><br>
                ✅ Cocok untuk data time series dengan tren<br>
                ⚡ Perhitungan cepat dan efisien<br>
                🎯 Parameter: Alpha & Beta<br>
            </p>
            <div style="margin-top:18px; padding:12px; background:linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); 
                        border-radius:10px; border: 2px solid #66bb6a;">
                <small style="color:#2e7d32; font-weight:600;"><b>📌 Use Case:</b> Prediksi jangka pendek dengan pola tren konsisten</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="model-card" style="margin-top:20px; min-height:280px; display:flex; flex-direction:column;">
            <h4 style="color:#8bc34a; font-size:1.4rem; margin-bottom:18px; font-weight:800;">
                🟣 SVR (Support Vector Regression)
            </h4>
            <p style="color:#33691e; line-height:2; font-size:1rem; font-weight:500; flex-grow:1;">
                <b style="color:#7cb342;">Keunggulan:</b><br>
                🤖 Machine learning untuk pola kompleks<br>
                🔍 Menggunakan Grid Search optimization<br>
                📈 Akurasi tinggi untuk data non-linear<br>
            </p>
            <div style="margin-top:18px; padding:12px; background:linear-gradient(135deg, #f1f8e9 0%, #dcedc8 100%); 
                        border-radius:10px; border: 2px solid #8bc34a;">
                <small style="color:#33691e; font-weight:600;"><b>📌 Use Case:</b> Prediksi dengan pola kompleks dan multivariabel</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="model-card" style="min-height:280px; display:flex; flex-direction:column;">
            <h4 style="color:#66bb6a; font-size:1.4rem; margin-bottom:18px; font-weight:800;">
                🟢 DES-PSO (DES + Particle Swarm Optimization)
            </h4>
            <p style="color:#33691e; line-height:2; font-size:1rem; font-weight:500; flex-grow:1;">
                <b style="color:#4caf50;">Keunggulan:</b><br>
                🎯 Optimasi parameter DES otomatis<br>
                📉 Mengurangi error prediksi<br>
                🔄 Kombinasi metode klasik & AI<br>
            </p>
            <div style="margin-top:18px; padding:12px; background:linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); 
                        border-radius:10px; border: 2px solid #66bb6a;">
                <small style="color:#2e7d32; font-weight:600;"><b>📌 Use Case:</b> Prediksi yang memerlukan tuning parameter optimal</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="model-card" style="margin-top:20px; min-height:280px; display:flex; flex-direction:column;">
            <h4 style="color:#7cb342; font-size:1.4rem; margin-bottom:18px; font-weight:800;">
                🔴 SVR-PSO (SVR + PSO Optimization)
            </h4>
            <p style="color:#33691e; line-height:2; font-size:1rem; font-weight:500; flex-grow:1;">
                <b style="color:#8bc34a;">Keunggulan:</b><br>
                🏆 Kombinasi terbaik ML dan optimasi<br>
                ⚙️ Hyperparameter tuning otomatis<br>
                💯 Akurasi maksimal untuk data kompleks<br>
            </p>
            <div style="margin-top:18px; padding:12px; background:linear-gradient(135deg, #f1f8e9 0%, #dcedc8 100%); 
                        border-radius:10px; border: 2px solid #8bc34a;">
                <small style="color:#33691e; font-weight:600;"><b>📌 Use Case:</b> Prediksi tingkat lanjut dengan akurasi tertinggi</small>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Panduan penggunaan
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 📚 Cara Menggunakan Aplikasi")
    
    steps = [
        ("1️⃣", "Upload Data", "Upload file CSV data hasil panen Anda", "linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%)", "#4caf50"),
        ("2️⃣", "Imputasi Missing Value", "Tangani data yang hilang dengan metode statistik", "linear-gradient(135deg, #fff9c4 0%, #fff59d 100%)", "#fbc02d"),
        ("3️⃣", "Split Data", "Bagi data menjadi training dan testing set", "linear-gradient(135deg, #b3e5fc 0%, #81d4fa 100%)", "#03a9f4"),
        ("4️⃣", "Pilih Model", "Pilih model prediksi dan atur parameter", "linear-gradient(135deg, #f1f8e9 0%, #dcedc8 100%)", "#8bc34a"),
        ("5️⃣", "Lihat Hasil", "Analisis hasil prediksi dan download laporan", "linear-gradient(135deg, #c8e6c9 0%, #a5d6a7 100%)", "#66bb6a"),
    ]
    
    for emoji, title, desc, bg_color, border_color in steps:
        st.markdown(f"""
        <div style="background:{bg_color}; padding:22px; border-radius:15px; margin:12px 0; 
                    border-left:6px solid {border_color}; transition:all 0.3s; box-shadow: 0 4px 12px rgba(0,0,0,0.1);">
            <p style="margin:0; color:#1b5e20;">
                <span style="font-size:1.8rem; margin-right:15px;">{emoji}</span>
                <b style="font-size:1.2rem; color:#2e7d32;">{title}</b><br>
                <span style="margin-left:50px; color:#33691e; font-size:1rem; font-weight:500;">{desc}</span>
            </p>
        </div>
        """, unsafe_allow_html=True)

elif selected == "📤 Upload Data":
    st.write("## 📤 Upload Data CSV")
    
    uploaded_file = st.file_uploader("📂 Upload 1 File Data (CSV)", type=["csv"])
    if uploaded_file:
        if "df_imputed" not in st.session_state or "uploaded_filename" not in st.session_state or st.session_state["uploaded_filename"] != uploaded_file.name:
            df = pd.read_csv(uploaded_file)
            
            # Bersihkan format angka Indonesia
            for col in df.columns:
                if df[col].dtype == 'object':
                    try:
                        sample = df[col].dropna().iloc[0] if len(df[col].dropna()) > 0 else None
                        if sample and isinstance(sample, str) and any(char.isdigit() for char in sample):
                            df[col] = df[col].str.replace('.', '', regex=False)
                            df[col] = df[col].str.replace(',', '.', regex=False)
                            df[col] = pd.to_numeric(df[col], errors='ignore')
                    except:
                        pass
            
            st.session_state["uploaded_filename"] = uploaded_file.name
            st.session_state["df_original"] = df.copy()
            st.session_state["df_imputed"] = None
            st.success("✅ File berhasil diunggah dan diproses!")
            
            converted_cols = [col for col in df.columns if df[col].dtype in ['int64', 'float64']]
            if converted_cols:
                st.info(f"🔄 Format angka Indonesia telah dikonversi untuk kolom: {', '.join(converted_cols)}")
        else:
            df = st.session_state["df_imputed"] if st.session_state["df_imputed"] is not None else st.session_state["df_original"]

        st.write("### 🧾 Cuplikan Data Asli")
        # Format tampilan dataframe dengan fungsi khusus
        display_df = format_dataframe_display(st.session_state["df_original"].head(10))
        st.dataframe(display_df)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Jumlah Data", f"{len(df)} baris")
        with col2:
            st.metric("Jumlah Kolom", f"{len(df.columns)} kolom")
        with col3:
            numeric_cols_count = len(df.select_dtypes(include=['number']).columns)
            st.metric("Kolom Numerik", f"{numeric_cols_count}")
        
        with st.expander("📋 Lihat Tipe Data Kolom"):
            dtype_info = pd.DataFrame({
                'Kolom': df.dtypes.index,
                'Tipe Data': df.dtypes.values.astype(str)
            })
            st.dataframe(dtype_info, use_container_width=True)
        
        with st.expander("📊 Statistik Deskriptif (Kolom Numerik)"):
            numeric_df = df.select_dtypes(include=['number'])
            if len(numeric_df.columns) > 0:
                st.dataframe(numeric_df.describe().T, use_container_width=True)
            else:
                st.warning("Tidak ada kolom numerik yang terdeteksi.")
        
        # === VISUALISASI DATA - Overview Komprehensif ===
        st.write("---")
        st.write("### 📊 Overview Data - Visualisasi Semua Fitur")
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if len(numeric_cols) > 0:
            # Buat subplot grid berdasarkan jumlah kolom numerik
            n_cols = len(numeric_cols)
            n_rows = (n_cols + 1) // 2  # 2 kolom per baris
            
            fig, axes = plt.subplots(n_rows, 2, figsize=(16, 5 * n_rows))
            fig.patch.set_facecolor('#ffffff')
            
            # Flatten axes jika lebih dari 1 baris
            if n_rows > 1:
                axes = axes.flatten()
            elif n_rows == 1:
                axes = [axes[0], axes[1]]
            
            # Plot untuk setiap fitur numerik
            for idx, col in enumerate(numeric_cols):
                ax = axes[idx]
                data = df[col].dropna()
                
                # Histogram dengan KDE
                ax.hist(data, bins=25, color='#66bb6a', alpha=0.7, edgecolor='black', density=True)
                
                # Tambahkan KDE line
                from scipy import stats
                try:
                    kde = stats.gaussian_kde(data)
                    x_range = np.linspace(data.min(), data.max(), 100)
                    ax.plot(x_range, kde(x_range), color='#f44336', linewidth=2.5, label='KDE')
                except:
                    pass
                
                # Statistik
                mean_val = data.mean()
                median_val = data.median()
                std_val = data.std()
                
                ax.axvline(mean_val, color='#2196f3', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
                ax.axvline(median_val, color='#ff9800', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
                
                ax.set_title(f'{col}\n(μ={mean_val:.2f}, σ={std_val:.2f})', 
                           fontsize=12, fontweight='bold', pad=10)
                ax.set_xlabel('Nilai', fontsize=10, fontweight='bold')
                ax.set_ylabel('Density/Frekuensi', fontsize=10, fontweight='bold')
                ax.legend(fontsize=8, loc='upper right')
                ax.grid(True, alpha=0.3, linestyle='--')
                ax.set_facecolor('#f8fdf9')
            
            # Hapus subplot yang tidak terpakai jika jumlah kolom ganjil
            if n_cols % 2 != 0:
                fig.delaxes(axes[-1])
            
            plt.suptitle('Distribusi Semua Fitur Numerik dalam Dataset', 
                        fontsize=16, fontweight='bold', y=1.00)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
            
            # Tambahkan informasi summary
            st.info(f"📊 **Total Fitur Numerik:** {n_cols} | **Total Data:** {len(df)} baris | **Missing Values:** {df.isnull().sum().sum()}")

        else:
            st.warning("⚠️ Tidak ada kolom numerik yang dapat divisualisasikan.")
    else:
        st.info("📁 Silakan upload file CSV untuk memulai.")

elif selected == "🔧 Imputasi Missing Value":
    st.write("## 🔧 Imputasi Missing Value")
    
    df = st.session_state.get("df_imputed")
    if df is None:
        df = st.session_state.get("df_original")
    if df is None:
        st.warning("⚠️ Silakan upload data terlebih dahulu di tahap '📤 Upload Data'.")
        st.stop()
    
    original_missing_info = st.session_state["df_original"].isnull().sum()
    original_total_missing = original_missing_info.sum()
    
    current_missing_info = df.isnull().sum()
    current_total_missing = current_missing_info.sum()

    st.write("### 🔍 Informasi Missing Value")
    if current_total_missing > 0:
        st.dataframe(current_missing_info[current_missing_info > 0])
    else:
        st.dataframe(current_missing_info)

    if original_total_missing > 0:
        st.warning(f"⚠️ Data original memiliki {original_total_missing} nilai yang hilang.")
        
        st.write("**Kolom dengan Missing Value (Data Original):**")
        original_missing_cols = original_missing_info[original_missing_info > 0]
        for col, count in original_missing_cols.items():
            st.write(f"- `{col}`: {count} nilai hilang ({count/len(st.session_state['df_original'])*100:.2f}%)")
        
        imputation_done = st.session_state.get("df_imputed") is not None and st.session_state["df_imputed"].isnull().sum().sum() == 0
        
        if not imputation_done:
            if st.button("🧩 Imputasi Missing Value (Mean)"):
                df_copy = df.copy()
                
                numeric_cols = df_copy.select_dtypes(include=['number']).columns
                non_numeric_cols = df_copy.select_dtypes(exclude=['number']).columns
                
                for col in numeric_cols:
                    if df_copy[col].isnull().sum() > 0:
                        mean_val = df_copy[col].mean()
                        df_copy[col].fillna(mean_val, inplace=True)
                
                for col in non_numeric_cols:
                    if df_copy[col].isnull().sum() > 0:
                        mode_val = df_copy[col].mode()
                        if len(mode_val) > 0:
                            df_copy[col].fillna(mode_val[0], inplace=True)
                
                st.session_state["df_imputed"] = df_copy.copy()
                st.session_state["imputation_done"] = True
                st.rerun()
        
        if imputation_done:
            st.success("✅ Missing value berhasil diimputasi!")
            st.info("📊 **Metode Imputasi:**\n- Kolom numerik: Mean (rata-rata)\n- Kolom non-numerik: Mode (nilai terbanyak)")
            
            st.write("---")
            st.write("### 📊 Perbandingan Data: Before & After Imputasi")
            
            col_before, col_after = st.columns(2)
            
            with col_before:
                st.markdown("**🔴 BEFORE (Data dengan Missing Value)**")
                display_before = format_dataframe_display(st.session_state["df_original"].head(10))
                st.dataframe(display_before, use_container_width=True, height=350)
                st.caption(f"⚠️ Total Missing Value: **{original_total_missing}**")
            
            with col_after:
                st.markdown("**✅ AFTER (Data Setelah Imputasi)**")
                imputed_df = st.session_state["df_imputed"]
                display_after = format_dataframe_display(imputed_df.head(10))
                st.dataframe(display_after, use_container_width=True, height=350)
                remaining_missing = imputed_df.isnull().sum().sum()
                st.caption(f"✅ Total Missing Value: **{remaining_missing}**")
            
            st.write("---")
            
            if remaining_missing == 0:
                st.success("🎉 Semua missing value telah berhasil ditangani!")
            else:
                st.warning(f"⚠️ Masih ada {remaining_missing} missing value yang tersisa.")
            
            st.info("💡 Data yang sudah diimputasi akan digunakan untuk split data.")
            
            # === VISUALISASI PERBANDINGAN BEFORE & AFTER ===
            st.write("---")
            st.write("### 📊 Visualisasi Perbandingan Distribusi: Before vs After Imputasi")
            
            df_original = st.session_state["df_original"]
            df_after = st.session_state["df_imputed"]
            
            numeric_cols = df_original.select_dtypes(include=['number']).columns.tolist()
            
            if len(numeric_cols) > 0:
                n_cols = len(numeric_cols)
                n_rows = (n_cols + 1) // 2  # 2 kolom per baris
                
                # Buat 2 figure (Before & After)
                col_viz1, col_viz2 = st.columns(2)
                
                with col_viz1:
                    st.markdown("**🔴 BEFORE - Distribusi Data Asli (dengan Missing Value)**")
                    
                    fig_before, axes_before = plt.subplots(n_rows, 2, figsize=(16, 5 * n_rows))
                    fig_before.patch.set_facecolor('#ffffff')
                    
                    # Flatten axes
                    if n_rows > 1:
                        axes_before = axes_before.flatten()
                    elif n_rows == 1:
                        axes_before = [axes_before[0], axes_before[1]]
                    
                    # Plot untuk setiap fitur numerik (BEFORE)
                    for idx, col in enumerate(numeric_cols):
                        ax = axes_before[idx]
                        data = df_original[col].dropna()
                        
                        # Histogram dengan KDE
                        ax.hist(data, bins=25, color='#ef5350', alpha=0.7, edgecolor='black', density=True)
                        
                        # Tambahkan KDE line
                        from scipy import stats
                        try:
                            kde = stats.gaussian_kde(data)
                            x_range = np.linspace(data.min(), data.max(), 100)
                            ax.plot(x_range, kde(x_range), color='#c62828', linewidth=2.5, label='KDE')
                        except:
                            pass
                        
                        # Statistik
                        mean_val = data.mean()
                        median_val = data.median()
                        std_val = data.std()
                        
                        ax.axvline(mean_val, color='#2196f3', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
                        ax.axvline(median_val, color='#ff9800', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
                        
                        ax.set_title(f'{col}\n(μ={mean_val:.2f}, σ={std_val:.2f})', 
                                   fontsize=11, fontweight='bold', pad=10)
                        ax.set_xlabel('Nilai', fontsize=9, fontweight='bold')
                        ax.set_ylabel('Density', fontsize=9, fontweight='bold')
                        ax.legend(fontsize=7, loc='upper right')
                        ax.grid(True, alpha=0.3, linestyle='--')
                        ax.set_facecolor('#fff5f5')
                        
                        # Tambahkan info missing value
                        missing_count = df_original[col].isnull().sum()
                        if missing_count > 0:
                            ax.text(0.98, 0.98, f'Missing: {missing_count}', 
                                   transform=ax.transAxes, fontsize=8, color='red',
                                   verticalalignment='top', horizontalalignment='right',
                                   bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
                    
                    # Hapus subplot yang tidak terpakai
                    if n_cols % 2 != 0:
                        fig_before.delaxes(axes_before[-1])
                    
                    plt.suptitle('BEFORE: Distribusi Data dengan Missing Value', 
                                fontsize=14, fontweight='bold', y=1.00, color='#c62828')
                    plt.tight_layout()
                    st.pyplot(fig_before)
                    plt.close()
                
                with col_viz2:
                    st.markdown("**✅ AFTER - Distribusi Data Setelah Imputasi**")
                    
                    fig_after, axes_after = plt.subplots(n_rows, 2, figsize=(16, 5 * n_rows))
                    fig_after.patch.set_facecolor('#ffffff')
                    
                    # Flatten axes
                    if n_rows > 1:
                        axes_after = axes_after.flatten()
                    elif n_rows == 1:
                        axes_after = [axes_after[0], axes_after[1]]
                    
                    # Plot untuk setiap fitur numerik (AFTER)
                    for idx, col in enumerate(numeric_cols):
                        ax = axes_after[idx]
                        data = df_after[col].dropna()
                        
                        # Histogram dengan KDE
                        ax.hist(data, bins=25, color='#66bb6a', alpha=0.7, edgecolor='black', density=True)
                        
                        # Tambahkan KDE line
                        from scipy import stats
                        try:
                            kde = stats.gaussian_kde(data)
                            x_range = np.linspace(data.min(), data.max(), 100)
                            ax.plot(x_range, kde(x_range), color='#2e7d32', linewidth=2.5, label='KDE')
                        except:
                            pass
                        
                        # Statistik
                        mean_val = data.mean()
                        median_val = data.median()
                        std_val = data.std()
                        
                        ax.axvline(mean_val, color='#2196f3', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
                        ax.axvline(median_val, color='#ff9800', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
                        
                        ax.set_title(f'{col}\n(μ={mean_val:.2f}, σ={std_val:.2f})', 
                                   fontsize=11, fontweight='bold', pad=10)
                        ax.set_xlabel('Nilai', fontsize=9, fontweight='bold')
                        ax.set_ylabel('Density', fontsize=9, fontweight='bold')
                        ax.legend(fontsize=7, loc='upper right')
                        ax.grid(True, alpha=0.3, linestyle='--')
                        ax.set_facecolor('#f1f8e9')
                        
                        # Tambahkan info complete
                        missing_count = df_after[col].isnull().sum()
                        ax.text(0.98, 0.98, f'Complete ✓', 
                               transform=ax.transAxes, fontsize=8, color='green',
                               verticalalignment='top', horizontalalignment='right',
                               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
                    
                    # Hapus subplot yang tidak terpakai
                    if n_cols % 2 != 0:
                        fig_after.delaxes(axes_after[-1])
                    
                    plt.suptitle('AFTER: Distribusi Data Setelah Imputasi', 
                                fontsize=14, fontweight='bold', y=1.00, color='#2e7d32')
                    plt.tight_layout()
                    st.pyplot(fig_after)
                    plt.close()
                
                # Tambahkan penjelasan
                st.info("""
                📊 **Cara Membaca Grafik Perbandingan:**
                - **Grafik Kiri (BEFORE)**: Distribusi data asli dengan missing values (warna merah)
                - **Grafik Kanan (AFTER)**: Distribusi data setelah imputasi (warna hijau)
                - **Perhatikan**: Bentuk distribusi seharusnya tidak berubah drastis setelah imputasi
                - **Mean & Median**: Nilai statistik untuk memvalidasi konsistensi data
                """)
            else:
                st.warning("⚠️ Tidak ada kolom numerik untuk divisualisasikan.")
    else:
        st.success("✅ Tidak ada missing value yang terdeteksi.")
        if st.session_state["df_imputed"] is None:
            st.session_state["df_imputed"] = df.copy()

elif selected == "✂️ Split Data":
    st.write("## ✂️ Split Data")
    
    df = st.session_state.get("df_imputed")
    if df is None:
        df = st.session_state.get("df_original")

    if df is None:
        st.warning("⚠️ Silakan upload dan imputasi data terlebih dahulu.")
        st.markdown('</div>', unsafe_allow_html=True)
        st.stop()

    st.write("### ✂️ Pilih Rasio Split Data")
    ratio_option = st.selectbox(
        "Pilih rasio data training & testing:",
        ["90:10", "80:20", "70:30", "60:40"]
    )
    ratio_map = {"90:10": 0.9, "80:20": 0.8, "70:30": 0.7, "60:40": 0.6}
    split_ratio = ratio_map[ratio_option]

    if st.button("🔧 Lakukan Split Data"):
        has_tahun = 'Tahun' in df.columns or 'tahun' in df.columns
        has_produksi = 'Produksi' in df.columns or 'produksi' in df.columns
        
        if not has_tahun or not has_produksi:
            st.error("❌ Pastikan kolom 'Tahun' dan 'Produksi' ada dalam dataset.")
        else:
            if df.isnull().sum().sum() > 0:
                st.error("❌ Masih terdapat missing value. Silakan lakukan imputasi terlebih dahulu.")
            else:
                tahun_col = 'Tahun' if 'Tahun' in df.columns else 'tahun'
                
                df = df.sort_values(tahun_col)
                n_train = int(len(df) * split_ratio)
                train = df.iloc[:n_train].copy()
                test = df.iloc[n_train:].copy()

                st.session_state["train"] = train
                st.session_state["test"] = test
                st.session_state["split_done"] = True

                st.success(f"✅ Data berhasil di-split ({ratio_option})")
                st.write(f"**Jumlah Data Training:** {len(train)}")
                st.write(f"**Jumlah Data Testing:** {len(test)}")

                st.write("### 📊 Cuplikan Data Training")
                display_train = format_dataframe_display(train.head())
                st.dataframe(display_train)

                st.write("### 📊 Cuplikan Data Testing")
                display_test = format_dataframe_display(test.head())
                st.dataframe(display_test)

elif selected == "🤖 Model Prediksi":
    st.write("## 🤖 Model Prediksi")
    
    if "split_done" not in st.session_state or not st.session_state["split_done"]:
        st.warning("⚠️ Silakan lakukan Split Data terlebih dahulu.")
        st.markdown('</div>', unsafe_allow_html=True)
        st.stop()
    
    st.write("### 🤖 Pilih Model Prediksi")
    model_choice = st.selectbox(
        "Pilih model yang ingin dijalankan:",
        ["DES", "DES-PSO", "SVR", "SVR-PSO"]
    )
    
    # Auto-reset normalisasi jika pindah dari SVR/SVR-PSO ke DES/DES-PSO
    if model_choice in ["DES", "DES-PSO"]:
        if st.session_state.get("normalization_done", False):
            st.session_state["normalization_done"] = False
            st.session_state.pop("train_normalized", None)
            st.session_state.pop("test_normalized", None)
            st.session_state.pop("scaler", None)
            st.session_state.pop("cols_normalized", None)
            st.session_state.pop("train_before_norm", None)
            st.session_state.pop("test_before_norm", None)
    
    # === NORMALISASI UNTUK SVR & SVR-PSO ===
    if model_choice in ["SVR", "SVR-PSO"]:
        st.write("---")
        st.write("### 🔄 Normalisasi Data (Wajib untuk SVR/SVR-PSO)")
        st.info("""
        💡 **Info Normalisasi yang Benar untuk SVR/SVR-PSO:**
        - **Fitur Input (X)**: Dinormalisasi secara global di sini untuk konsistensi
        - **Target (Y/Produksi)**: TETAP akan dinormalisasi secara internal di model untuk training
        - **Prediksi**: Model akan otomatis inverse transform ke nilai asli
        - **Keuntungan**: Normalisasi X konsisten antar kecamatan, tapi Y tetap dioptimalkan per kecamatan
        - Formula: `(X - mean) / std` untuk input, `(Y - mean) / std` untuk training internal
        """)
        
        normalization_done = st.session_state.get("normalization_done", False)
        
        # Tombol untuk reset normalisasi
        col_norm_btn1, col_norm_btn2 = st.columns([3, 1])
        
        with col_norm_btn1:
            if not normalization_done:
                if st.button("🔄 Lakukan Normalisasi Data (StandardScaler)", type="primary"):
                    from sklearn.preprocessing import StandardScaler
                    
                    # Ambil data dari session state
                    train = st.session_state["train"].copy()
                    test = st.session_state["test"].copy()
                    
                    # Simpan data asli (sebelum normalisasi)
                    st.session_state["train_before_norm"] = train.copy()
                    st.session_state["test_before_norm"] = test.copy()
                    
                    # Kolom numerik yang akan dinormalisasi (kecuali Tahun dan Produksi)
                    # PENTING: Produksi (target) TIDAK boleh dinormalisasi!
                    numeric_cols = train.select_dtypes(include=['number']).columns.tolist()
                    cols_to_normalize = [col for col in numeric_cols 
                                        if col not in ['Tahun', 'tahun', 'Produksi', 'produksi']]
                    
                    if len(cols_to_normalize) == 0:
                        st.error("❌ Tidak ada fitur yang bisa dinormalisasi (semua kolom adalah Tahun atau Produksi)")
                        st.stop()
                    
                    # Inisialisasi StandardScaler
                    scaler = StandardScaler()
                    
                    # Fit scaler pada data training (HANYA fitur input, BUKAN target)
                    scaler.fit(train[cols_to_normalize])
                    
                    # Transform data training dan testing (HANYA fitur input)
                    train[cols_to_normalize] = scaler.transform(train[cols_to_normalize])
                    test[cols_to_normalize] = scaler.transform(test[cols_to_normalize])
                    
                    # Simpan data normalized dan scaler
                    st.session_state["train_normalized"] = train.copy()
                    st.session_state["test_normalized"] = test.copy()
                    st.session_state["scaler"] = scaler
                    st.session_state["normalization_done"] = True
                    st.session_state["cols_normalized"] = cols_to_normalize
                    
                    st.success("✅ Data berhasil dinormalisasi menggunakan StandardScaler!")
                    st.info(f"📊 **Fitur yang dinormalisasi:** {', '.join(cols_to_normalize)}")
                    st.warning("⚠️ **Penting:** Kolom 'Produksi' (target) TIDAK dinormalisasi agar model dapat memprediksi nilai asli.")
                    st.rerun()
        
        with col_norm_btn2:
            if normalization_done:
                if st.button("🔄 Reset Normalisasi", type="secondary"):
                    st.session_state["normalization_done"] = False
                    st.session_state.pop("train_normalized", None)
                    st.session_state.pop("test_normalized", None)
                    st.session_state.pop("scaler", None)
                    st.session_state.pop("cols_normalized", None)
                    st.session_state.pop("train_before_norm", None)
                    st.session_state.pop("test_before_norm", None)
                    st.success("✅ Normalisasi telah direset!")
                    st.rerun()
        
        if normalization_done:
            st.success("✅ Data telah dinormalisasi dengan **StandardScaler** (Z-score) dan siap digunakan untuk training model!")
            
            # Preview Data Hasil Normalisasi
            st.write("#### 📊 Preview Data Hasil Normalisasi")
            
            col_preview1, col_preview2 = st.columns(2)
            
            with col_preview1:
                st.markdown("**🔴 BEFORE Normalisasi (Data Training)**")
                display_before = format_dataframe_display(st.session_state["train_before_norm"].head(10))
                st.dataframe(display_before, use_container_width=True, height=300)
            
            with col_preview2:
                st.markdown("**✅ AFTER Normalisasi (Data Training - Z-score)**")
                display_after = format_dataframe_display(st.session_state["train_normalized"].head(10))
                st.dataframe(display_after, use_container_width=True, height=300)
            
            st.info(f"🔢 **Kolom yang dinormalisasi:** {', '.join(st.session_state['cols_normalized'])}")
            st.info("📊 **StandardScaler (Z-score):** Setiap fitur ditransformasi menjadi mean=0 dan std=1. Formula: `(X - mean) / std`")
            st.success("✅ **Strategi Hybrid:** Fitur input dinormalisasi global, target (Produksi) akan dinormalisasi internal per kecamatan saat training untuk hasil optimal!")
            
            # === VISUALISASI PERBANDINGAN BEFORE & AFTER NORMALISASI ===
            st.write("---")
            st.write("### 📊 Visualisasi Perbandingan: Before vs After Normalisasi (StandardScaler)")
            
            train_before = st.session_state["train_before_norm"]
            train_after = st.session_state["train_normalized"]
            
            # HANYA tampilkan kolom yang benar-benar dinormalisasi
            numeric_cols = st.session_state["cols_normalized"]  # Hanya fitur yang dinormalisasi
            
            if len(numeric_cols) > 0:
                st.info(f"📊 **Grafik menampilkan {len(numeric_cols)} fitur yang dinormalisasi:** {', '.join(numeric_cols)}")
                st.warning("⚠️ **Catatan:** Kolom 'Produksi' TIDAK ditampilkan karena tidak dinormalisasi (tetap nilai asli)")
                
                n_cols = len(numeric_cols)
                n_rows = (n_cols + 1) // 2
                
                col_viz_norm1, col_viz_norm2 = st.columns(2)
                
                with col_viz_norm1:
                    st.markdown("**🔴 BEFORE Normalisasi - Distribusi Data Asli**")
                    
                    fig_before_norm, axes_before_norm = plt.subplots(n_rows, 2, figsize=(16, 5 * n_rows))
                    fig_before_norm.patch.set_facecolor('#ffffff')
                    
                    if n_rows > 1:
                        axes_before_norm = axes_before_norm.flatten()
                    elif n_rows == 1:
                        axes_before_norm = [axes_before_norm[0], axes_before_norm[1]]
                    
                    for idx, col in enumerate(numeric_cols):
                        ax = axes_before_norm[idx]
                        data = train_before[col].dropna()
                        
                        ax.hist(data, bins=25, color='#ef5350', alpha=0.7, edgecolor='black', density=True)
                        
                        from scipy import stats
                        try:
                            kde = stats.gaussian_kde(data)
                            x_range = np.linspace(data.min(), data.max(), 100)
                            ax.plot(x_range, kde(x_range), color='#c62828', linewidth=2.5, label='KDE')
                        except:
                            pass
                        
                        mean_val = data.mean()
                        median_val = data.median()
                        std_val = data.std()
                        
                        ax.axvline(mean_val, color='#2196f3', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')
                        ax.axvline(median_val, color='#ff9800', linestyle='--', linewidth=2, label=f'Median: {median_val:.2f}')
                        
                        ax.set_title(f'{col}\n(μ={mean_val:.2f}, σ={std_val:.2f}, Range: [{data.min():.2f}, {data.max():.2f}])', 
                                   fontsize=10, fontweight='bold', pad=10)
                        ax.set_xlabel('Nilai Asli', fontsize=9, fontweight='bold')
                        ax.set_ylabel('Density', fontsize=9, fontweight='bold')
                        ax.legend(fontsize=7, loc='upper right')
                        ax.grid(True, alpha=0.3, linestyle='--')
                        ax.set_facecolor('#fff5f5')
                    
                    if n_cols % 2 != 0:
                        fig_before_norm.delaxes(axes_before_norm[-1])
                    
                    plt.suptitle('BEFORE: Distribusi Fitur Input Sebelum Normalisasi', 
                                fontsize=14, fontweight='bold', y=1.00, color='#c62828')
                    plt.tight_layout()
                    st.pyplot(fig_before_norm)
                    plt.close()
                
                with col_viz_norm2:
                    st.markdown("**✅ AFTER Normalisasi - Distribusi Z-score (μ≈0, σ≈1)**")
                    
                    fig_after_norm, axes_after_norm = plt.subplots(n_rows, 2, figsize=(16, 5 * n_rows))
                    fig_after_norm.patch.set_facecolor('#ffffff')
                    
                    if n_rows > 1:
                        axes_after_norm = axes_after_norm.flatten()
                    elif n_rows == 1:
                        axes_after_norm = [axes_after_norm[0], axes_after_norm[1]]
                    
                    for idx, col in enumerate(numeric_cols):
                        ax = axes_after_norm[idx]
                        data = train_after[col].dropna()
                        
                        ax.hist(data, bins=25, color='#66bb6a', alpha=0.7, edgecolor='black', density=True)
                        
                        from scipy import stats
                        try:
                            kde = stats.gaussian_kde(data)
                            x_range = np.linspace(data.min(), data.max(), 100)
                            ax.plot(x_range, kde(x_range), color='#2e7d32', linewidth=2.5, label='KDE')
                        except:
                            pass
                        
                        mean_val = data.mean()
                        median_val = data.median()
                        std_val = data.std()
                        
                        ax.axvline(mean_val, color='#2196f3', linestyle='--', linewidth=2, label=f'Mean: {mean_val:.4f}')
                        ax.axvline(median_val, color='#ff9800', linestyle='--', linewidth=2, label=f'Median: {median_val:.4f}')
                        
                        # Tambahkan referensi garis di μ=0 dan σ=±1
                        ax.axvline(0, color='#9e9e9e', linestyle=':', linewidth=2, label='Target μ=0', alpha=0.8)
                        ax.axvline(1, color='#9e9e9e', linestyle=':', linewidth=1.5, label='Target σ=±1', alpha=0.6)
                        ax.axvline(-1, color='#9e9e9e', linestyle=':', linewidth=1.5, alpha=0.6)
                        
                        # Highlight range berdasarkan std
                        ax.axvspan(-2, 2, alpha=0.1, color='green', label='±2σ range')
                        
                        ax.set_title(f'{col}\n(μ={mean_val:.4f}, σ={std_val:.4f}) → Normalized!', 
                                   fontsize=10, fontweight='bold', pad=10)
                        ax.set_xlabel('Z-score (StandardScaler)', fontsize=9, fontweight='bold')
                        ax.set_ylabel('Density', fontsize=9, fontweight='bold')
                        ax.legend(fontsize=6, loc='upper right')
                        ax.grid(True, alpha=0.3, linestyle='--')
                        ax.set_facecolor('#f1f8e9')
                        
                        # Set range yang lebih jelas untuk melihat perbedaan
                        data_range = max(abs(data.min()), abs(data.max()))
                        ax.set_xlim(-data_range*1.1, data_range*1.1)
                    
                    if n_cols % 2 != 0:
                        fig_after_norm.delaxes(axes_after_norm[-1])
                    
                    plt.suptitle('AFTER: Distribusi Fitur Input Setelah StandardScaler (Z-score)', 
                                fontsize=14, fontweight='bold', y=1.00, color='#2e7d32')
                    plt.tight_layout()
                    st.pyplot(fig_after_norm)
                    plt.close()
                
                st.success("""
                🎯 **Perbedaan Jelas Terlihat Sekarang!**
                
                📊 **Cara Membaca Grafik Normalisasi (StandardScaler):**
                - **Grafik Kiri (BEFORE)**: Distribusi data asli dengan range nilai original (warna merah)
                - **Grafik Kanan (AFTER)**: Distribusi data setelah Z-score normalization (warna hijau)
                - **Perhatikan Perubahan Drastis**:
                  * **Mean BEFORE**: Nilai besar (ribuan) → **Mean AFTER**: Mendekati 0
                  * **Range BEFORE**: Bervariasi → **Range AFTER**: Umumnya -3 sampai +3
                  * **Garis Target**: Abu-abu menunjukkan μ=0 dan σ=±1 (tujuan StandardScaler)
                  * **Distribusi**: Bentuk tetap sama, tapi **posisi dan skala berubah drastis!**
                - **StandardScaler Effect**: Data di-center ke 0 dan di-scale ke std=1
                - **Nilai Negatif**: Sekarang ada (di kiri mean), menunjukkan transformasi berhasil!
                """)
            else:
                st.warning("⚠️ Tidak ada fitur yang dinormalisasi untuk divisualisasikan.")
            
            st.write("---")
    
    st.write("### ⚙️ Pengaturan Parameter (Opsional)")
    
    with st.expander("🔧 Klik untuk mengatur parameter model", expanded=False):
        st.info("💡 **Tip:** Gunakan parameter default untuk hasil standar, atau sesuaikan untuk eksperimen.")
        
        if model_choice == "DES":
            st.markdown("**Parameter DES:**")
            alpha = st.number_input("Alpha (α)", min_value=0.0, max_value=1.0, value=0.2, step=0.01, format="%.2f")
            beta = 1 - alpha
            st.info(f"📊 Beta (β) otomatis dihitung: **{beta:.2f}** (β = 1 - α)")
            custom_params = {"alpha": alpha, "beta": beta}
            
        elif model_choice == "DES-PSO":
            col1, col2 = st.columns(2)
            with col1:
                n_particles = st.number_input("Jumlah Partikel", min_value=10, max_value=100, value=50, step=5)
            with col2:
                n_iterations = st.number_input("Jumlah Iterasi", min_value=10, max_value=200, value=100, step=10)
            
            col3, col4, col5 = st.columns(3)
            with col3:
                w = st.number_input("w (Inertia)", min_value=0.1, max_value=1.0, value=0.7, step=0.1, format="%.1f")
            with col4:
                c1 = st.number_input("c1 (Cognitive)", min_value=0.1, max_value=3.0, value=1.4, step=0.1, format="%.1f")
            with col5:
                c2 = st.number_input("c2 (Social)", min_value=0.1, max_value=3.0, value=1.4, step=0.1, format="%.1f")
            
            custom_params = {"n_particles": n_particles, "n_iterations": n_iterations, "w": w, "c1": c1, "c2": c2}
            
        elif model_choice == "SVR":
            c_input = st.text_input("Nilai C (pisahkan dengan koma)", value="0.1, 1, 10, 100, 1000")
            gamma_input = st.text_input("Nilai Gamma (pisahkan dengan koma)", value="0.001, 0.01, 0.1, 1, scale, auto")
            epsilon_input = st.text_input("Nilai Epsilon (pisahkan dengan koma)", value="0.01, 0.1, 0.5, 1.0")
            
            try:
                c_values = [float(val.strip()) for val in c_input.split(',')]
                gamma_values = [val.strip() if val.strip() in ['scale', 'auto'] else float(val.strip()) for val in gamma_input.split(',')]
                epsilon_values = [float(val.strip()) for val in epsilon_input.split(',')]
                
                total_combinations = len(c_values) * len(gamma_values) * len(epsilon_values)
                st.success(f"✅ Total kombinasi: **{total_combinations}**")
                
                custom_params = {"C_values": c_values, "gamma_values": gamma_values, "epsilon_values": epsilon_values}
            except Exception as e:
                st.error(f"❌ Error parsing parameter: {str(e)}")
                custom_params = None
                
        elif model_choice == "SVR-PSO":
            col1, col2, col3 = st.columns(3)
            with col1:
                n_particles_svr = st.number_input("Jumlah Partikel", min_value=10, max_value=100, value=50, step=5, key="np_svr")
            with col2:
                n_iterations_svr = st.number_input("Jumlah Iterasi", min_value=10, max_value=200, value=100, step=10, key="ni_svr")
            with col3:
                random_seed_svr = st.number_input("Random Seed", min_value=0, max_value=100, value=5, step=1)
            
            col4, col5 = st.columns(2)
            with col4:
                st.write("**Lower Bounds:**")
                lb_c = st.number_input("C Min", value=0.1, format="%.2f", key="lb_c")
                lb_epsilon = st.number_input("Epsilon Min", value=0.0001, format="%.4f", key="lb_e")
                lb_gamma = st.number_input("Gamma Min", value=0.0001, format="%.4f", key="lb_g")
            with col5:
                st.write("**Upper Bounds:**")
                ub_c = st.number_input("C Max", value=1000.0, format="%.1f", key="ub_c")
                ub_epsilon = st.number_input("Epsilon Max", value=10.0, format="%.1f", key="ub_e")
                ub_gamma = st.number_input("Gamma Max", value=1.0, format="%.2f", key="ub_g")
            
            col6, col7, col8 = st.columns(3)
            with col6:
                w_svr = st.number_input("w (Inertia)", value=0.8, format="%.1f", key="w_svr")
            with col7:
                c1_svr = st.number_input("c1 (Cognitive)", value=1.7, format="%.1f", key="c1_svr")
            with col8:
                c2_svr = st.number_input("c2 (Social)", value=1.3, format="%.1f", key="c2_svr")
            
            custom_params = {
                "n_particles": n_particles_svr, "n_iterations": n_iterations_svr, "random_seed": random_seed_svr,
                "lb": [lb_c, lb_epsilon, lb_gamma], "ub": [ub_c, ub_epsilon, ub_gamma],
                "w": w_svr, "c1": c1_svr, "c2": c2_svr
            }

    if st.button("🚀 Jalankan Model"):
        if "train" not in st.session_state or "test" not in st.session_state:
            st.error("❌ Data belum di-split.")
        else:
            # Untuk SVR dan SVR-PSO, cek apakah normalisasi sudah dilakukan
            if model_choice in ["SVR", "SVR-PSO"]:
                if not st.session_state.get("normalization_done", False):
                    st.error("❌ Normalisasi data wajib dilakukan untuk model SVR/SVR-PSO. Silakan lakukan normalisasi terlebih dahulu.")
                    st.stop()
                
                # Gunakan data yang sudah dinormalisasi
                train = st.session_state["train_normalized"]
                test = st.session_state["test_normalized"]
                st.info("✅ Menggunakan data yang sudah dinormalisasi untuk training model SVR/SVR-PSO")
            else:
                # Untuk DES dan DES-PSO, gunakan data asli
                train = st.session_state["train"]
                test = st.session_state["test"]

            with st.spinner(f"Sedang menjalankan model {model_choice}..."):
                if model_choice == "DES":
                    if 'custom_params' in locals():
                        hasil = run_des(train, test, alpha=custom_params['alpha'], beta=custom_params['beta'])
                    else:
                        hasil = run_des(train, test)
                        
                elif model_choice == "DES-PSO":
                    if 'custom_params' in locals():
                        hasil = run_des_pso(train, test, n_particles=custom_params['n_particles'],
                                          n_iter=custom_params['n_iterations'], w=custom_params['w'],
                                          c1=custom_params['c1'], c2=custom_params['c2'])
                    else:
                        hasil = run_des_pso(train, test)
                        
                elif model_choice == "SVR":
                    if 'custom_params' in locals() and custom_params is not None:
                        hasil = run_svr(train, test, C_values=custom_params['C_values'],
                                      gamma_values=custom_params['gamma_values'],
                                      epsilon_values=custom_params['epsilon_values'],
                                      use_scaling=False)  # Data sudah di-scale dari button
                    else:
                        hasil = run_svr(train, test, use_scaling=False)  # Data sudah di-scale dari button
                    
                elif model_choice == "SVR-PSO":
                    if 'custom_params' in locals():
                        hasil = run_svr_pso(train, test, n_particles=custom_params['n_particles'],
                                          n_iter=custom_params['n_iterations'], random_seed=custom_params['random_seed'],
                                          lb=custom_params['lb'], ub=custom_params['ub'],
                                          w=custom_params['w'], c1=custom_params['c1'], c2=custom_params['c2'],
                                          use_scaling=False)  # Data sudah di-scale dari button
                    else:
                        hasil = run_svr_pso(train, test, use_scaling=False)  # Data sudah di-scale dari button
            
            # Simpan hasil ke session state
            st.session_state["hasil"] = hasil
            st.session_state["model_choice"] = model_choice
            
            st.success(f"✅ Model {model_choice} berhasil dijalankan!")
            st.info("📊 Silakan lihat hasil di menu **📊 Hasil Prediksi**")

elif selected == "📊 Hasil Prediksi":
    st.write("## 📊 Hasil Prediksi")
    
    hasil = st.session_state.get("hasil")
    model_choice = st.session_state.get("model_choice")

    if hasil is None or model_choice is None:
        st.warning("⚠️ Belum ada hasil prediksi. Silakan jalankan model terlebih dahulu di menu **🤖 Model Prediksi**.")
        st.markdown('</div>', unsafe_allow_html=True)
        st.stop()

    st.subheader(f"📈 Hasil Evaluasi Model {model_choice}")

    try:
        col1, col2 = st.columns(2)
        with col1:
            st.metric("MAPE Keseluruhan (%)", f"{hasil['mape']:.2f}")
        with col2:
            st.metric("RMSE Keseluruhan", f"{hasil['rmse']:.2f}")

        if "fig" in hasil and hasil["fig"] is not None:
            st.pyplot(hasil["fig"])
        else:
            st.info("📊 Grafik hasil prediksi belum tersedia.")

        if "details" in hasil and hasil["details"]:
            st.write("### 📊 Hasil Prediksi Detail")

            details_df = pd.DataFrame(hasil["details"])
            result_df = details_df[['Kabupaten', 'Kecamatan', 'Tahun', 'Produksi_Prediksi', 'Produksi_Aktual', 'Error_Persen']].copy()
            result_df = result_df.rename(columns={'Error_Persen': 'MAPE (%)'})

            # Format dengan fungsi khusus untuk konsistensi
            display_df = format_dataframe_display(result_df)

            st.dataframe(display_df, use_container_width=True, height=400)

            csv_df = display_df.copy()
            csv = csv_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Hasil Prediksi (CSV)",
                data=csv,
                file_name=f"hasil_prediksi_{model_choice}.csv",
                mime="text/csv"
            )
        else:
            st.info("Belum ada detail hasil prediksi yang dapat ditampilkan.")

    except Exception as e:
        st.error(f"❌ Terjadi kesalahan saat menampilkan hasil: {str(e)}")

elif selected == "🎯 Prediksi Manual":
    st.write("## 🎯 Prediksi Manual dengan Model SVR-PSO Global")
    
    st.info("""
    💡 **Fitur Prediksi Manual:**
    - Gunakan model SVR-PSO Global yang sudah dilatih
    - Input nilai fitur secara manual untuk prediksi
    - Pilih kabupaten dan kecamatan yang ingin diprediksi
    - Hasil prediksi langsung ditampilkan
    
    ⚠️ **Penting:**
    - Pastikan model `model_SVR_PSO_GLOBAL.pkl` sudah dilatih terlebih dahulu
    - Model harus berisi data untuk kombinasi kabupaten-kecamatan yang dipilih
    - Jika hasil prediksi tidak sesuai, periksa informasi model di bagian "ℹ️ Informasi Model"
    """)
    
    # Load model SVR-PSO Global
    model_path = os.path.join(os.path.dirname(__file__), "model_SVR_PSO_GLOBAL.pkl")
    
    if not os.path.exists(model_path):
        st.error(f"❌ Model tidak ditemukan di: {model_path}")
        st.info("Silakan pastikan file 'model_SVR_PSO_GLOBAL.pkl' tersedia.")
        st.stop()
    
    try:
        import pickle
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        st.success("✅ Model SVR-PSO Global berhasil dimuat!")
        
        # Tampilkan informasi model
        with st.expander("ℹ️ Informasi Model"):
            st.write(f"**Tipe Model:** {type(model_data).__name__}")
            if isinstance(model_data, dict):
                st.write("**Komponen Model:**")
                
                # Cek apakah ini model per region
                sample_keys = list(model_data.keys())[:5]
                is_region_model = any(isinstance(k, tuple) and len(k) == 2 for k in sample_keys)
                
                if is_region_model:
                    st.write("🗺️ **Format: Model per Kabupaten-Kecamatan**")
                    st.write(f"📊 Total kombinasi region: {len(model_data)}")
                    st.write("**Contoh region yang tersedia:**")
                    for key in sample_keys:
                        if isinstance(key, tuple):
                            st.write(f"  - {key[0]} - {key[1]}")
                else:
                    st.write("🌍 **Format: Model Global Tunggal**")
                    st.write("**Keys dalam model:**")
                    for key in model_data.keys():
                        st.write(f"- `{key}`: {type(model_data[key]).__name__}")
                    
                    # Tampilkan fitur jika ada
                    if 'features' in model_data:
                        st.write(f"\n**📋 Fitur yang digunakan model:**")
                        for i, feat in enumerate(model_data['features'], 1):
                            st.write(f"  {i}. {feat}")
                    
                    # Info scaler
                    if 'scaler_X' in model_data:
                        st.write(f"\n**📏 Scaler X:** {type(model_data['scaler_X']).__name__}")
                    if 'scaler_y' in model_data:
                        st.write(f"**📏 Scaler y:** {type(model_data['scaler_y']).__name__}")
            elif hasattr(model_data, '__dict__'):
                st.write("**Atribut Model:**")
                for attr in dir(model_data):
                    if not attr.startswith('_'):
                        st.write(f"- {attr}")
            
            st.markdown("---")
            st.markdown("""
            **📝 Catatan:**
            - Model dilatih dengan fitur: `Luas_Tanam`, `Luas_Panen`, `Produktivitas`, `luas_sawah`, `tahun_num`
            - Hasil prediksi dalam satuan **Ton**
            - Model menggunakan **2 scaler**: scaler_X (untuk input) dan scaler_y (untuk output)
            """)
        
        # === PILIH KABUPATEN DAN KECAMATAN ===
        st.write("---")
        st.write("### 📍 Pilih Lokasi Prediksi")
        
        # Data kabupaten dan kecamatan di Madura
        kabupaten_kecamatan = {
            "Bangkalan": ["Bangkalan", "Socah", "Burneh", "Kamal", "Arosbaya", "Geger", 
                         "Kokop", "Kwanyar", "Tanah Merah", "Tragah", "Sepulu", "Blega",
                         "Modung", "Konang", "Galis", "Labang", "Klampis", "Tanjung Bumi"],
            "Sampang": ["Sampang", "Camplong", "Omben", "Kedungdung", "Jrengik", "Torjun",
                       "Pangarengan", "Robatal", "Sreseh", "Ketapang", "Sokobanah", "Karangpenang",
                       "Banyuates", "Tambelangan"],
            "Pamekasan": ["Pamekasan", "Proppo", "Palengan", "Pegantenan", "Larangan", 
                         "Pademawu", "Waru", "Batumarmar", "Galis", "Kadur", "Pakong",
                         "Pasean", "Tlanakan"],
            "Sumenep": ["Sumenep", "Kota Sumenep", "Batuan", "Lenteng", "Ganding", "Guluk-Guluk",
                       "Pasongsongan", "Saronggi", "Giligenting", "Talango", "Kalianget",
                       "Pragaan", "Bluto", "Dasuk", "Manding", "Batuputih", "Gapura",
                       "Batang-Batang", "Rubaru", "Dungkek", "Nonggunong", "Gayam",
                       "Raas", "Sapeken", "Arjasa", "Kangayan", "Masalembu"]
        }
        
        col1, col2 = st.columns(2)
        
        with col1:
            kabupaten = st.selectbox(
                "🏛️ Pilih Kabupaten:",
                options=list(kabupaten_kecamatan.keys())
            )
        
        with col2:
            kecamatan = st.selectbox(
                "🏘️ Pilih Kecamatan:",
                options=kabupaten_kecamatan[kabupaten]
            )
        
        st.success(f"📍 Lokasi dipilih: **Kecamatan {kecamatan}, Kabupaten {kabupaten}**")
        
        # === INPUT FITUR MANUAL ===
        st.write("---")
        st.write("### 📝 Input Nilai Fitur untuk Prediksi")
        
        st.markdown("""
        <div style="background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%); 
                    padding: 15px; border-radius: 10px; border-left: 5px solid #4caf50; margin-bottom: 20px;">
            <p style="margin: 0; color: #1b5e20; font-weight: 600;">
                💡 <b>Panduan Input:</b> Masukkan nilai untuk setiap fitur di bawah ini. 
                Pastikan nilai sesuai dengan satuan yang digunakan dalam data training.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Fitur sesuai dengan data CSV: Tahun, Luas_Tanam, Luas_Panen, Produktivitas, luas_sawah
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**📅 Tahun & Lokasi**")
            tahun = st.number_input(
                "Tahun:",
                min_value=2000,
                max_value=2050,
                value=2024,
                step=1,
                help="Tahun prediksi"
            )
            
            st.markdown("**� Data Lahan**")
            luas_tanam = st.number_input(
                "Luas Tanam (Ha):",
                min_value=0.0,
                value=1000.0,
                step=10.0,
                help="Luas lahan yang ditanam dalam hektar"
            )
            
            luas_panen = st.number_input(
                "Luas Panen (Ha):",
                min_value=0.0,
                value=950.0,
                step=10.0,
                help="Luas lahan yang dipanen dalam hektar"
            )
        
        with col2:
            st.markdown("**📊 Data Produksi**")
            produktivitas = st.number_input(
                "Produktivitas (Ton/Ha):",
                min_value=0.0,
                value=5.5,
                step=0.1,
                format="%.2f",
                help="Produktivitas dalam ton per hektar"
            )
            
            luas_sawah = st.number_input(
                "Luas Sawah (Ha):",
                min_value=0.0,
                value=1200.0,
                step=10.0,
                help="Total luas sawah dalam hektar"
            )
        
        # === TOMBOL PREDIKSI ===
        st.write("---")
        
        if st.button("🚀 Prediksi Hasil Panen", type="primary", use_container_width=True):
            try:
                # Siapkan data input sesuai dengan fitur di data CSV
                # Urutan fitur sesuai training model: Luas_Tanam, Luas_Panen, Produktivitas, luas_sawah, tahun_num
                input_features = pd.DataFrame({
                    'Luas_Tanam': [luas_tanam],
                    'Luas_Panen': [luas_panen],
                    'Produktivitas': [produktivitas],
                    'luas_sawah': [luas_sawah],
                    'tahun_num': [tahun]  # Tahun sebagai fitur numerik
                })
                
                st.write("#### 📋 Data Input yang Akan Diprediksi:")
                
                # Tampilkan dalam format yang lebih rapi (format Indonesia)
                input_display = pd.DataFrame({
                    'Fitur': ['Tahun', 'Luas Tanam (Ha)', 'Luas Panen (Ha)', 'Produktivitas (Ton/Ha)', 'Luas Sawah (Ha)'],
                    'Nilai': [
                        tahun, 
                        format_number_id(luas_tanam, decimals=2), 
                        format_number_id(luas_panen, decimals=2), 
                        format_number_id(produktivitas, decimals=2), 
                        format_number_id(luas_sawah, decimals=2)
                    ]
                })
                st.dataframe(input_display, use_container_width=True, hide_index=True)
                
                # Informasi debug
                with st.expander("🔍 Debug Info - Data yang Dikirim ke Model"):
                    st.write("**Shape:**", input_features.shape)
                    st.write("**Columns:**", list(input_features.columns))
                    st.write("**Values:**")
                    st.dataframe(input_features)
                
                # Lakukan prediksi
                with st.spinner("🔄 Melakukan prediksi..."):
                    # Cek apakah model adalah dictionary dengan scaler dan model
                    if isinstance(model_data, dict):
                        # Cek format model global dengan scaler_X dan scaler_y
                        if 'model' in model_data and 'scaler_X' in model_data:
                            # Format: {'model': SVR, 'scaler_X': StandardScaler, 'scaler_y': StandardScaler, 'features': list}
                            model = model_data['model']
                            scaler_X = model_data['scaler_X']
                            scaler_y = model_data.get('scaler_y', None)  # scaler untuk target (y)
                            features = model_data.get('features', None)
                            
                            # Cek urutan fitur
                            if features:
                                st.info(f"📋 Fitur yang digunakan model: {', '.join(features)}")
                                # Pastikan urutan fitur sesuai
                                input_features = input_features[features]
                            
                            # Transform input dengan scaler_X
                            input_normalized = scaler_X.transform(input_features)
                            
                            # Prediksi (hasilnya masih dalam skala normalized)
                            prediction_scaled = model.predict(input_normalized)
                            
                            # Inverse transform hasil prediksi dengan scaler_y
                            if scaler_y is not None:
                                prediction = scaler_y.inverse_transform(prediction_scaled.reshape(-1, 1))
                                prediction = prediction.flatten()
                                st.info("✅ Menggunakan model global dengan scaler_X dan scaler_y")
                            else:
                                prediction = prediction_scaled
                                st.info("✅ Menggunakan model global dengan scaler_X saja")
                        
                        # Cek apakah ini adalah kumpulan model per region
                        elif any(isinstance(k, tuple) for k in model_data.keys()):
                            # Format: {('Kabupaten', 'Kecamatan'): {'model': model_obj, 'scaler': scaler_obj}}
                            region_key = (kabupaten, kecamatan)
                            
                            if region_key in model_data:
                                region_model = model_data[region_key]
                                if isinstance(region_model, dict) and 'model' in region_model:
                                    model = region_model['model']
                                    
                                    # Cek apakah ada scaler
                                    if 'scaler' in region_model and region_model['scaler'] is not None:
                                        scaler = region_model['scaler']
                                        input_normalized = scaler.transform(input_features)
                                        prediction = model.predict(input_normalized)
                                        st.info(f"✅ Menggunakan model untuk {kabupaten} - {kecamatan}")
                                    else:
                                        prediction = model.predict(input_features)
                                        st.info(f"ℹ️ Model {kabupaten} - {kecamatan} tanpa scaler")
                                else:
                                    prediction = region_model.predict(input_features)
                                    st.info(f"✅ Prediksi untuk {kabupaten} - {kecamatan}")
                            else:
                                st.error(f"❌ Model untuk {kabupaten} - {kecamatan} tidak ditemukan.")
                                st.info("💡 Kemungkinan kombinasi kabupaten-kecamatan ini belum ada dalam model.")
                                available_regions = [k for k in model_data.keys() if isinstance(k, tuple)]
                                st.info(f"🔍 Total region tersedia: {len(available_regions)}")
                                st.stop()
                        
                        elif 'scaler' in model_data and 'model' in model_data:
                            # Model global dengan single scaler
                            scaler = model_data['scaler']
                            model = model_data['model']
                            
                            input_normalized = scaler.transform(input_features)
                            prediction = model.predict(input_normalized)
                            st.info("✅ Menggunakan model global dengan scaler tunggal")
                        
                        else:
                            st.error("❌ Struktur model tidak dikenali.")
                            st.info(f"🔍 Keys dalam model: {list(model_data.keys())}")
                            st.stop()
                    else:
                        # Model langsung
                        prediction = model_data.predict(input_features)
                        st.info("ℹ️ Menggunakan model langsung")
                    
                    hasil_prediksi = prediction[0]
                
                # Validasi hasil prediksi
                if hasil_prediksi < 0:
                    st.warning(f"⚠️ **Perhatian:** Hasil prediksi negatif ({format_number_id(hasil_prediksi)} Ton)")
                    st.info("""
                    **Kemungkinan penyebab:**
                    - Model mungkin belum dilatih dengan baik untuk kombinasi nilai input ini
                    - Data input berada di luar range data training
                    - Scaler tidak sesuai dengan data training
                    
                    **Saran:**
                    - Pastikan nilai input sesuai dengan range data historis
                    - Cek apakah kombinasi kabupaten-kecamatan ada dalam data training
                    - Pertimbangkan melatih ulang model dengan data yang lebih lengkap
                    """)
                elif hasil_prediksi > 100000:
                    st.warning(f"⚠️ **Perhatian:** Hasil prediksi sangat tinggi ({format_number_id(hasil_prediksi)} Ton)")
                    st.info("Nilai prediksi mungkin tidak realistis. Periksa kembali input data.")
                
                # Tampilkan hasil
                st.write("---")
                st.write("### 🎯 Hasil Prediksi")
                
                # Format angka untuk tampilan (format Indonesia)
                hasil_formatted = format_number_id(hasil_prediksi, decimals=2)
                
                # Card hasil prediksi
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #4caf50 0%, #66bb6a 100%); 
                            padding: 30px; border-radius: 20px; text-align: center; 
                            box-shadow: 0 8px 20px rgba(76, 175, 80, 0.4); margin: 20px 0;">
                    <h2 style="color: white; margin: 0; font-size: 1.2rem; font-weight: 600;">
                        📍 Prediksi Hasil Panen
                    </h2>
                    <h3 style="color: white; margin: 10px 0; font-size: 0.95rem;">
                        Kecamatan {kecamatan}, Kabupaten {kabupaten}
                    </h3>
                    <div style="background: rgba(255,255,255,0.2); padding: 20px; 
                                border-radius: 15px; margin: 15px 0;">
                        <h1 style="color: white; margin: 0; font-size: 3rem; font-weight: 800;">
                            {hasil_formatted}
                        </h1>
                        <p style="color: white; margin: 10px 0; font-size: 1.3rem; font-weight: 600;">
                            TON
                        </p>
                    </div>
                    <p style="color: white; margin: 0; font-size: 0.9rem; opacity: 0.9;">
                        🤖 Prediksi menggunakan Model SVR-PSO Global
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Detail prediksi
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric(
                        label="📊 Hasil Prediksi",
                        value=f"{format_number_id(hasil_prediksi)} Ton",
                        help="Prediksi hasil panen dalam satuan ton"
                    )
                
                with col2:
                    if luas_panen > 0:
                        produktivitas_aktual = (hasil_prediksi) / luas_panen
                        st.metric(
                            label="🌾 Produktivitas Hasil",
                            value=f"{format_number_id(produktivitas_aktual)} Ton/Ha",
                            help="Produktivitas hasil berdasarkan prediksi"
                        )
                    else:
                        st.metric(
                            label="🌾 Produktivitas Hasil",
                            value="N/A",
                            help="Luas panen harus > 0"
                        )
                
                with col3:
                    st.metric(
                        label="📍 Lokasi",
                        value=f"{kecamatan}",
                        delta=kabupaten,
                        help="Kecamatan dan kabupaten yang diprediksi"
                    )
                
                # Informasi tambahan
                st.write("---")
                st.info("""
                ℹ️ **Catatan:**
                - Hasil prediksi ini berdasarkan model SVR-PSO Global yang telah dilatih
                - Akurasi prediksi tergantung pada kualitas data input
                - Gunakan prediksi ini sebagai referensi, bukan keputusan mutlak
                - Untuk hasil lebih akurat, pastikan nilai input sesuai dengan kondisi aktual
                """)
                
                # Export hasil
                st.write("---")
                result_df = pd.DataFrame({
                    'Kabupaten': [kabupaten],
                    'Kecamatan': [kecamatan],
                    'Tahun': [tahun],
                    'Luas_Tanam_Ha': [luas_tanam],
                    'Luas_Panen_Ha': [luas_panen],
                    'Produktivitas_Ton_Ha': [produktivitas],
                    'Luas_Sawah_Ha': [luas_sawah],
                    'Hasil_Prediksi_Produksi_Ton': [hasil_prediksi]
                })
                
                csv = result_df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Hasil Prediksi (CSV)",
                    data=csv,
                    file_name=f"prediksi_manual_{kabupaten}_{kecamatan}_{tahun}.csv",
                    mime="text/csv"
                )
                
            except Exception as e:
                st.error(f"❌ Terjadi kesalahan saat prediksi: {str(e)}")
                st.info("💡 Pastikan semua nilai input sudah benar dan model compatible dengan fitur yang diinputkan.")
                
                # Tampilkan detail error untuk debugging
                with st.expander("🔍 Detail Error (untuk debugging)"):
                    import traceback
                    st.code(traceback.format_exc())
        
        # Contoh prediksi
        st.write("---")
        with st.expander("💡 Contoh Nilai Input"):
            st.markdown("""
            Berikut adalah contoh nilai input yang dapat digunakan berdasarkan data historis:
            
            **Contoh 1: Bangkalan - Arosbaya (2024)**
            - Tahun: 2024
            - Luas Tanam: 3.313 Ha
            - Luas Panen: 3.169 Ha
            - Produktivitas: 3,91 Ton/Ha
            - Luas Sawah: 2.131 Ha
            - Produksi Aktual: 12.377,48 Ton
            
            **Contoh 2: Sumenep - Kota Sumenep (2024)**
            - Tahun: 2024
            - Luas Tanam: 1.704 Ha
            - Luas Panen: 1.713 Ha
            - Produktivitas: 5,99 Ton/Ha
            - Luas Sawah: 737 Ha
            - Produksi Aktual: 10.163,83 Ton
            
            **Contoh 3: Pamekasan - Pademawu (2023)**
            - Tahun: 2023
            - Luas Tanam: 4.450 Ha
            - Luas Panen: 5.862 Ha
            - Produktivitas: 4,79 Ton/Ha
            - Luas Sawah: 4.450 Ha
            - Produksi Aktual: 12.794 Ton
            """)
        
        # Troubleshooting
        with st.expander("🔧 Troubleshooting - Hasil Prediksi Tidak Sesuai"):
            st.markdown("""
            ### ❓ Mengapa hasil prediksi negatif atau tidak masuk akal?
            
            **Kemungkinan Penyebab:**
            
            1. **Model Belum Dilatih untuk Region Tersebut**
               - Buka "ℹ️ Informasi Model" untuk melihat region yang tersedia
               - Pastikan kombinasi kabupaten-kecamatan ada dalam model
            
            2. **File Model Salah atau Corrupt**
               - Pastikan `model_SVR_PSO_GLOBAL.pkl` adalah hasil training yang benar
               - Coba latih ulang model di menu "🤖 Model Prediksi"
            
            3. **Urutan Fitur Tidak Sesuai**
               - Model dilatih dengan urutan: Luas_Tanam, Luas_Panen, Produktivitas, luas_sawah, tahun_num
               - Pastikan tidak ada perubahan struktur data
            
            4. **Scaler Tidak Sesuai**
               - Jika model menggunakan scaler, pastikan scaler tersimpan dengan benar
               - Cek di "🔍 Debug Info" apakah scaler digunakan
            
            5. **Data Input di Luar Range Training**
               - Nilai yang terlalu ekstrim dapat menghasilkan prediksi tidak akurat
               - Gunakan nilai dalam range data historis (2021-2024)
            
            **Solusi:**
            
            ✅ **Latih Ulang Model**
            1. Pergi ke menu "📤 Upload Data"
            2. Upload data CSV yang lengkap
            3. Lakukan preprocessing (Imputasi, Split Data)
            4. Latih model di menu "🤖 Model Prediksi"
            5. Pilih model "SVR-PSO"
            6. Tunggu hingga training selesai
            7. Model akan otomatis tersimpan
            
            ✅ **Verifikasi Model**
            - Buka "ℹ️ Informasi Model" untuk cek struktur
            - Lihat apakah region (kabupaten-kecamatan) tersedia
            - Cek di "🔍 Debug Info" untuk melihat data yang dikirim ke model
            
            ✅ **Gunakan Nilai Realistis**
            - Lihat contoh di "💡 Contoh Nilai Input"
            - Sesuaikan dengan data historis wilayah yang dipilih
            """)
    
    except Exception as e:
        st.error(f"❌ Gagal memuat model: {str(e)}")
        with st.expander("🔍 Detail Error"):
            import traceback
            st.code(traceback.format_exc())

# === FOOTER ===
st.markdown("""
<div class="footer">
    © 2025 Prediksi Hasil Panen Padi di Madura — dibuat oleh <b>Nur Rohma Widiya Ningsih</b>
</div>
""", unsafe_allow_html=True)
