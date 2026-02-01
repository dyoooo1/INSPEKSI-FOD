import streamlit as st
import pandas as pd
from datetime import datetime

st.title("📸 Aplikasi Inspeksi FOD")
st.write("Klik tombol di bawah untuk memotret temuan di lapangan.")

# Tombol Kamera
foto = st.camera_input("Ambil Foto FOD")

if foto:
    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    st.image(foto, caption=f"Temuan tercatat pada: {waktu}")
    st.success(f"Berhasil! Data tercatat pada jam {waktu}")
    
    # Tabel hasil (Simulasi Server)
    df = pd.DataFrame([{"Waktu": waktu, "Status": "Data Aman di Server"}])
    st.table(df)
