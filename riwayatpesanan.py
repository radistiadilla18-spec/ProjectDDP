import streamlit as st
import pandas as pd

def format_rp(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

if "pemesanan" not in st.session_state:
    st.session_state.pemesanan = []
st.subheader("Daftar Riwayat Pemesanan")

if len(st.session_state.pemesanan) == 0:
    st.info(
        "Belum ada data pemesanan. Silahkan pilih menu **Pesan Tiket** pada Menu Pesan Tiket untuk membuat pesanan."
    )
else:
    df = pd.DataFrame(st.session_state.pemesanan)

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.metric("Total Transaksi", len(df))
    with col_m2:
        st.metric("Total Pembayaran", format_rp(df["Total"].sum()))

    st.dataframe(df, use_container_width=True)

    st.subheader("Cari Pemesanan")
    cari = st.text_input("Masukkan nama pemesan, kode booking, atau kategori tiket")
    if cari:
        mask = (
            df["Nama Pemesan"].str.contains(cari, case=False, na=False)
            | df["Kode Booking"].str.contains(cari, case=False, na=False)
            | df["Kategori Tiket"].str.contains(cari, case=False, na=False)
        )
        st.dataframe(df[mask], use_container_width=True)
