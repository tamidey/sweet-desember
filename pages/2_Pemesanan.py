
import streamlit as st
from pengolahan_data import baca_data, simpan_transaksi
from tampilan import terapkan_tampilan

terapkan_tampilan()

st.title("🛒 Keranjang dan Pemesanan")
st.write("Pilih dessert yang ingin kamu pesan.")

if "keranjang" not in st.session_state:
    st.session_state.keranjang = {}

produk = baca_data("Produk")

st.subheader("Tambah Produk")

pilihan = produk[produk["stok"] > 0]

if not pilihan.empty:
    nama_produk = st.selectbox(
        "Pilih dessert",
        pilihan["nama_produk"].tolist()
    )

    item = pilihan[
        pilihan["nama_produk"] == nama_produk
    ].iloc[0]

    st.write(f"Harga: Rp{int(item['harga']):,}")
    st.write(f"Stok tersedia: {int(item['stok'])}")

    jumlah = st.number_input(
        "Jumlah pesanan",
        min_value=1,
        max_value=int(item["stok"]),
        value=1
    )

    if st.button(
        "Tambahkan ke Keranjang",
        key="tambah"
    ):
        id_produk = item["id_produk"]
        jumlah_lama = st.session_state.keranjang.get(
            id_produk, 0
        )

        if jumlah_lama + jumlah <= int(item["stok"]):
            st.session_state.keranjang[id_produk] = (
                jumlah_lama + jumlah
            )
            st.success("Produk berhasil ditambahkan!")
        else:
            st.warning("Jumlah pesanan melebihi stok.")
else:
    st.warning("Semua produk sedang habis.")

st.divider()
st.subheader("Isi Keranjang")

keranjang = st.session_state.keranjang
total = 0

if keranjang:
    for id_produk, jumlah in keranjang.items():
        item = produk[
            produk["id_produk"] == id_produk
        ].iloc[0]

        subtotal = int(item["harga"]) * jumlah
        total += subtotal

        st.write(
            f"**{item['nama_produk']}** — {jumlah} buah "
            f"= Rp{subtotal:,}"
        )

    st.markdown(f"### Total: Rp{total:,}")

    if st.button(
        "Kosongkan Keranjang",
        key="kosongkan"
    ):
        st.session_state.keranjang = {}
        st.rerun()

    st.divider()
    st.subheader("Data Pemesan")

    with st.form("form_pemesanan"):
        nama = st.text_input("Nama pelanggan")
        telepon = st.text_input("Nomor telepon (opsional)")

        konfirmasi = st.form_submit_button(
            "Buat Pesanan",
            key="buat_pesanan"
        )

    if konfirmasi:
        if not nama.strip():
            st.error("Nama pelanggan harus diisi.")
        else:
            berhasil, hasil = simpan_transaksi(
                nama.strip(),
                telepon.strip(),
                keranjang
            )

            if berhasil:
                st.success(
                    f"Pesanan berhasil dibuat! Nomor: {hasil}"
                )
                st.session_state.keranjang = {}
                st.info("Status pembayaran: Belum Dibayar.")
                st.rerun()
            else:
                st.error(hasil)

else:
    st.info("Keranjang masih kosong.")
