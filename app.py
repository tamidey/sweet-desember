
import streamlit as st
from pengolahan_data import buat_database

st.set_page_config(
    page_title="Sweet December",
    page_icon="🍰",
    layout="wide"
)

buat_database()

toko = [
    st.Page("beranda.py", title="Beranda", icon="🏠", default=True),
    st.Page("pages/1_Katalog.py", title="Katalog Dessert", icon="🍰"),
    st.Page("pages/2_Pemesanan.py", title="Pemesanan", icon="🛒")
]

pengelolaan = [
    st.Page("pages/3_Pengelolaan_Penjualan.py", title="Data Penjualan", icon="📋"),
    st.Page("pages/4_Analisis_Penjualan.py", title="Statistik Penjualan", icon="📊")
]

halaman = st.navigation({
    "Toko": toko,
    "Pengelolaan Toko": pengelolaan
})

halaman.run()
