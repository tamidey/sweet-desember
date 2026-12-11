
import streamlit as st
from tampilan import terapkan_tampilan

terapkan_tampilan()

# Banner Sweet December

st.title("Sweet December 🍰")
st.subheader("A Little Sweetness in Every December")

st.write(
    "Temukan dessert favorit untuk menemani "
    "setiap momen manismu."
)

st.divider()

# Dessert spesial
st.subheader("🎄 Christmas Special Edition")
st.write("Nikmati pilihan dessert spesial Sweet December.")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.subheader("🍓 Strawberry Shortcake")
        st.write("Cake lembut dengan rasa strawberry.")
        st.markdown("**Rp35.000**")

with col2:
    with st.container(border=True):
        st.subheader("🧁 Christmas Cupcake")
        st.write("Cupcake spesial edisi Natal.")
        st.markdown("**Rp18.000**")

with col3:
    with st.container(border=True):
        st.subheader("🍪 Christmas Cookies")
        st.write("Cookies renyah untuk menemani Desember.")
        st.markdown("**Rp22.000**")

st.divider()

# Keunggulan toko
st.subheader("✨ Kenapa Memilih Sweet December?")

a, b, c = st.columns(3)

with a:
    st.markdown("### 🍰 Beragam Dessert")
    st.caption("Berbagai pilihan dessert untuk selera berbeda.")

with b:
    st.markdown("### 🎁 Menu Spesial")
    st.caption("Pilihan menu dengan nuansa Natal.")

with c:
    st.markdown("### 🛒 Mudah Dipesan")
    st.caption("Pilih produk dan buat pesanan dengan mudah.")

st.divider()

st.info(
    "Yuk, kunjungi Katalog Dessert dan temukan "
    "pilihan favoritmu!"
)
