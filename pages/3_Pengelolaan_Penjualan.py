
import streamlit as st
from pengolahan_data import baca_data
from tampilan import terapkan_tampilan

terapkan_tampilan()
st.title("📋 Data Penjualan")
st.write("Daftar transaksi Sweet December.")

transaksi = baca_data("Transaksi")
detail = baca_data("Detail_Transaksi")

if transaksi.empty:
    st.info("Belum ada transaksi yang tercatat.")
else:
    total_transaksi = len(transaksi)
    total_omzet = transaksi["total_harga"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Jumlah Transaksi", total_transaksi)
    col2.metric("Total Penjualan", f"Rp{total_omzet:,.0f}")
    st.divider()

    st.subheader("Riwayat Transaksi")
    st.dataframe(transaksi, use_container_width=True, hide_index=True)

    st.subheader("Detail Produk Terjual")
    if not detail.empty:
        st.dataframe(detail, use_container_width=True, hide_index=True)

    with open("data/data_sweet_december.xlsx", "rb") as file:
        st.download_button(
            "Unduh Data Penjualan",
            data=file,
            file_name="data_sweet_december.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
