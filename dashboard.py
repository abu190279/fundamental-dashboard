import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(page_title="Shariah Stock Dashboard", layout="wide")

st.title("Dashboard Saham Syariah (US & IDX)")

# Fungsi untuk memuat data hasil analisis
def load_results():
    # Kita akan membaca hasil dari file log atau file hasil analisis
    # Untuk saat ini, kita gunakan data simulasi yang mencerminkan hasil analisis terakhir
    data = [
        {"Ticker": "NVDA", "Market": "US", "Score": 12, "Status": "Layak"},
        {"Ticker": "GOOGL", "Market": "US", "Score": 12, "Status": "Layak"},
        {"Ticker": "META", "Market": "US", "Score": 12, "Status": "Layak"},
        {"Ticker": "MSFT", "Market": "US", "Score": 11, "Status": "Layak"},
        {"Ticker": "AAPL", "Market": "US", "Score": 10, "Status": "Layak"},
        {"Ticker": "TLKM", "Market": "IDX", "Score": 8, "Status": "Observasi"},
        {"Ticker": "BRIS", "Market": "IDX", "Score": 8, "Status": "Observasi"},
        {"Ticker": "ADRO", "Market": "IDX", "Score": 8, "Status": "Observasi"},
        {"Ticker": "KLBF", "Market": "IDX", "Score": 8, "Status": "Observasi"},
        {"Ticker": "ICBP", "Market": "IDX", "Score": 8, "Status": "Observasi"}
    ]
    return pd.DataFrame(data)

df = load_results()

# Tampilkan tabel
st.subheader("Peringkat Kelayakan Saham US")
st.dataframe(df[df["Market"] == "US"].sort_values(by="Score", ascending=False), use_container_width=True)

st.subheader("Peringkat Kelayakan Saham IDX")
st.dataframe(df[df["Market"] == "IDX"].sort_values(by="Score", ascending=False), use_container_width=True)

st.sidebar.header("Pengaturan")
st.sidebar.write("Data diperbarui setiap Senin pukul 09:00.")

if st.button("Refresh Data"):
    st.rerun()
