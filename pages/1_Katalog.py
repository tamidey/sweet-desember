
import streamlit as st
from pengolahan_data import baca_data
from tampilan import terapkan_tampilan

terapkan_tampilan()

st.title("🍰 Katalog Dessert")
st.write("Temukan dessert favoritmu di Sweet December!")

produk = baca_data("Produk")

gambar_produk = {
    "P001": "strawberry.jpg",
    "P002": "brownies.jpg",
    "P003": "cupcake.jpg",
    "P004": "red_velvet.jpg",
    "P005": "cookies.jpg"
}

kategori = st.selectbox(
    "Pilih kategori dessert",
    ["Semua"] + list(produk["kategori"].unique())
)

if kategori != "Semua":
    produk = produk[produk["kategori"] == kategori]

st.divider()

kolom = st.columns(3)

for index, (_, item) in enumerate(produk.iterrows()):
    with kolom[index % 3]:
        with st.container(border=True):

            nama_gambar = gambar_produk.get(
                item["id_produk"]
            )

            if nama_gambar:
                st.image(
                    f"assets/images/{nama_gambar}",
                    use_container_width=True
                )

            st.subheader(item["nama_produk"])
            st.caption(item["kategori"])

            st.markdown(
                f"### Rp{int(item['harga']):,}"
            )

            st.write(
                f"Stok tersedia: {int(item['stok'])}"
            )

            if item["stok"] > 0:
                if st.button(
                    "Pilih Produk",
                    key=f"produk_{item['id_produk']}",
                    use_container_width=True
                ):
                    keranjang = st.session_state.setdefault(
                        "keranjang", {}
                    )

                    id_produk = item["id_produk"]
                    jumlah_lama = keranjang.get(id_produk, 0)

                    if jumlah_lama < int(item["stok"]):
                        keranjang[id_produk] = jumlah_lama + 1
                        st.switch_page(
                            "pages/2_Pemesanan.py"
                        )
                    else:
                        st.warning(
                            "Jumlah pesanan sudah mencapai stok."
                        )
            else:
                st.warning("Stok habis.")
