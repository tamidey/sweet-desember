
import pandas as pd
from pathlib import Path
from datetime import datetime

LOKASI_DATA = Path(__file__).parent / "data" / "data_sweet_december.xlsx"


def buat_database():
    LOKASI_DATA.parent.mkdir(parents=True, exist_ok=True)

    if not LOKASI_DATA.exists():
        produk = pd.DataFrame([
            ["P001", "Strawberry Shortcake", "Cake", 35000, 20],
            ["P002", "Chocolate Brownies", "Brownies", 25000, 25],
            ["P003", "Christmas Cupcake", "Christmas Edition", 18000, 30],
            ["P004", "Red Velvet Cake", "Cake", 40000, 15],
            ["P005", "Christmas Cookies", "Christmas Edition", 22000, 30]
        ], columns=[
            "id_produk", "nama_produk", "kategori", "harga", "stok"
        ])

        pelanggan = pd.DataFrame(columns=[
            "id_pelanggan", "nama_pelanggan", "nomor_telepon"
        ])

        transaksi = pd.DataFrame(columns=[
            "id_transaksi", "tanggal", "id_pelanggan",
            "total_harga", "status_pembayaran"
        ])

        detail = pd.DataFrame(columns=[
            "id_detail", "id_transaksi", "id_produk",
            "nama_produk", "jumlah", "harga", "subtotal"
        ])

        with pd.ExcelWriter(LOKASI_DATA, engine="openpyxl") as writer:
            produk.to_excel(writer, sheet_name="Produk", index=False)
            pelanggan.to_excel(writer, sheet_name="Pelanggan", index=False)
            transaksi.to_excel(writer, sheet_name="Transaksi", index=False)
            detail.to_excel(writer, sheet_name="Detail_Transaksi", index=False)


def baca_data(sheet):
    return pd.read_excel(LOKASI_DATA, sheet_name=sheet)


def simpan_semua_data(data):
    with pd.ExcelWriter(LOKASI_DATA, engine="openpyxl") as writer:
        for nama_sheet, isi in data.items():
            isi.to_excel(writer, sheet_name=nama_sheet, index=False)


def nomor_baru(data, kolom, awalan):
    if data.empty:
        nomor = 1
    else:
        angka = (
            data[kolom]
            .astype(str)
            .str.replace(awalan, "", regex=False)
        )
        angka = pd.to_numeric(angka, errors="coerce").dropna()
        nomor = int(angka.max()) + 1 if not angka.empty else 1

    return f"{awalan}{nomor:04d}"


def simpan_transaksi(nama, telepon, keranjang):
    if not keranjang:
        return False, "Keranjang masih kosong."

    data = {
        "Produk": baca_data("Produk"),
        "Pelanggan": baca_data("Pelanggan"),
        "Transaksi": baca_data("Transaksi"),
        "Detail_Transaksi": baca_data("Detail_Transaksi")
    }

    produk = data["Produk"]
    pelanggan = data["Pelanggan"]
    transaksi = data["Transaksi"]
    detail = data["Detail_Transaksi"]

    # Validasi seluruh pesanan sebelum mengubah stok
    for id_produk, jumlah in keranjang.items():
        if not isinstance(jumlah, int) or jumlah <= 0:
            return False, "Jumlah pesanan tidak valid."

        baris = produk[produk["id_produk"] == id_produk]

        if baris.empty:
            return False, f"Produk {id_produk} tidak ditemukan."

        if int(baris.iloc[0]["stok"]) < jumlah:
            return False, f"Stok {id_produk} tidak mencukupi."

    id_transaksi = nomor_baru(
        transaksi, "id_transaksi", "TRX"
    )

    id_pelanggan = nomor_baru(
        pelanggan, "id_pelanggan", "PLG"
    )

    total = 0
    detail_baru = []

    for id_produk, jumlah in keranjang.items():
        indeks = produk.index[
            produk["id_produk"] == id_produk
        ][0]

        item = produk.loc[indeks]

        harga = int(item["harga"])
        subtotal = harga * jumlah
        total += subtotal

        produk.loc[indeks, "stok"] = int(item["stok"]) - jumlah

        id_detail = nomor_baru(
            pd.concat([detail, pd.DataFrame(detail_baru)], ignore_index=True),
            "id_detail",
            "DTL"
        )

        detail_baru.append({
            "id_detail": id_detail,
            "id_transaksi": id_transaksi,
            "id_produk": id_produk,
            "nama_produk": item["nama_produk"],
            "jumlah": jumlah,
            "harga": harga,
            "subtotal": subtotal
        })

    pelanggan_baru = pd.DataFrame([{
        "id_pelanggan": id_pelanggan,
        "nama_pelanggan": nama,
        "nomor_telepon": telepon
    }])

    transaksi_baru = pd.DataFrame([{
        "id_transaksi": id_transaksi,
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "id_pelanggan": id_pelanggan,
        "total_harga": total,
        "status_pembayaran": "Belum Dibayar"
    }])

    data["Produk"] = produk
    data["Pelanggan"] = pd.concat(
        [pelanggan, pelanggan_baru], ignore_index=True
    )
    data["Transaksi"] = pd.concat(
        [transaksi, transaksi_baru], ignore_index=True
    )
    data["Detail_Transaksi"] = pd.concat(
        [detail, pd.DataFrame(detail_baru)], ignore_index=True
    )

    simpan_semua_data(data)

    return True, id_transaksi
