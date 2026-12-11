
import streamlit as st
import pandas as pd
import plotly.express as px
from pengolahan_data import baca_data
from tampilan import terapkan_tampilan

terapkan_tampilan()
st.title("📊 Statistik Penjualan")
st.write("Pantau perkembangan penjualan Sweet December.")

transaksi = baca_data("Transaksi")
detail = baca_data("Detail_Transaksi")

if transaksi.empty:
    st.info("Belum ada data penjualan untuk dianalisis.")
else:
    omzet = transaksi["total_harga"].sum()
    jumlah_transaksi = len(transaksi)
    rata_rata = omzet / jumlah_transaksi

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Omzet", f"Rp{omzet:,.0f}")
    col2.metric("Jumlah Transaksi", jumlah_transaksi)
    col3.metric("Rata-rata Transaksi", f"Rp{rata_rata:,.0f}")

    st.divider()

    detail["jumlah"] = pd.to_numeric(
        detail["jumlah"], errors="coerce"
    ).fillna(0)

    penjualan_produk = (
        detail.groupby("nama_produk")["jumlah"]
        .sum()
        .reset_index()
        .sort_values("jumlah", ascending=False)
    )

    st.subheader("Produk Paling Banyak Terjual")

    fig_produk = px.bar(
        penjualan_produk,
        x="nama_produk",
        y="jumlah",
        color="nama_produk",
        title="Jumlah Produk Terjual"
    )

    st.plotly_chart(fig_produk, use_container_width=True)

    produk = baca_data("Produk")

    gabungan = detail.merge(
        produk[["id_produk", "kategori"]],
        on="id_produk",
        how="left"
    )

    gabungan["subtotal"] = pd.to_numeric(
        gabungan["subtotal"], errors="coerce"
    ).fillna(0)

    kategori = (
        gabungan.groupby("kategori")["subtotal"]
        .sum()
        .reset_index()
    )

    st.subheader("Omzet Berdasarkan Kategori")

    if not kategori.empty:
        fig_kategori = px.pie(
            kategori,
            names="kategori",
            values="subtotal",
            title="Kontribusi Omzet per Kategori"
        )

        st.plotly_chart(fig_kategori, use_container_width=True)

    transaksi["tanggal"] = pd.to_datetime(
        transaksi["tanggal"], errors="coerce"
    )

    tren = (
        transaksi.dropna(subset=["tanggal"])
        .assign(tanggal=lambda x: x["tanggal"].dt.date)
        .groupby("tanggal")["total_harga"]
        .sum()
        .reset_index()
    )

    st.subheader("Tren Omzet Penjualan")

    if not tren.empty:
        fig_tren = px.line(
            tren,
            x="tanggal",
            y="total_harga",
            markers=True,
            title="Perkembangan Omzet"
        )

        st.plotly_chart(fig_tren, use_container_width=True)
