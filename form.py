from datetime import datetime
import uuid
import pandas as pd
import streamlit as st

# Jenis tiket dan harga awal
HARGA_TIKET_DEFAULT = {
    "Festival / Standing": {"harga": 400000, "kuota": 100},
    "CAT 2 (Tribun Tengah)": {"harga": 700000, "kuota": 70},
    "CAT 1 (Tribun Depan)": {"harga": 1300000, "kuota": 50},
    "VIP Seating": {"harga": 1850000, "kuota": 25},
}

BIAYA_ADMIN_PER_TIKET = 10000
MAX_TIKET_PER_TRANSAKSI = 4

KOLOM_RIWAYAT = [
    "Kode Booking",
    "Waktu",
    "Nama Pemesan",
    "Email",
    "No. WA",
    "NIK/Paspor",
    "Hari Konser",
    "Kategori Tiket",
    "Jumlah",
    "Subtotal",
    "Biaya Admin",
    "Diskon",
    "Total",
    "Metode Bayar",
    "Status",
]


def format_rp(angka):
    # input angka diubah menjadi format rupiah (string)
    return f"Rp {int(angka):,}".replace(",", ".")


if "tiket_info" not in st.session_state:
    st.session_state.tiket_info = {k: v.copy() for k, v in HARGA_TIKET_DEFAULT.items()}

if "pemesanan" not in st.session_state:
    st.session_state.pemesanan = []

st.title("Aplikasi Pemesanan & Riwayat Tiket Konser")

st.subheader("Formulir Pemesanan Tiket Konser")
st.caption(
    "Silakan lengkapi data diri dan pilih kategori tiket sebelum melakukan pemesanan."
)

with st.expander("Lihat Ringkasan Harga & Ketersediaan Kuota", expanded=True):
    for nama, info in st.session_state.tiket_info.items():
        st.write(
            f"- **{nama}**: {format_rp(info['harga'])} "
            f"*(Tersisa {info['kuota']} tiket)*"
        )

st.divider()

with st.form("form_tiket_konser", clear_on_submit=False):
    st.subheader("1. Data Pemesan")
    nama_lengkap = st.text_input(
        "Nama Lengkap (sesuai KTP/identitas)*",
        placeholder="Contoh: Jefri Nichol",
    )
    col1, col2 = st.columns(2)
    with col1:
        email = st.text_input(
            "Email Aktif*", placeholder="jefrinichol@email.com"
        )
    with col2:
        no_hp = st.text_input("Nomor WhatsApp*", placeholder="0882xxxxxxx")

    nik_paspor = st.text_input(
        "Nomor NIK / Paspor*",
        placeholder="16 digit NIK atau nomor paspor",
    )

    st.subheader("2. Detail Tiket & Jadwal")
    kolom_hari, kolom_kat = st.columns(2)
    with kolom_hari:
        hari_konser = st.selectbox(
            "Pilih Hari Konser",
            options=["Day 1 - Jumat", "Day 2 - Sabtu", "Day 3 - Minggu"],
        )
    with kolom_kat:
        kategori = st.selectbox(
            "Kategori Tiket",
            options=list(st.session_state.tiket_info.keys()),
        )

    jumlah_tiket = st.number_input(
        f"Jumlah Tiket (Maks. {MAX_TIKET_PER_TRANSAKSI} per transaksi)",
        min_value=1,
        max_value=MAX_TIKET_PER_TRANSAKSI,
        value=1,
        step=1,
    )

    kode_promo = st.text_input(
        "Kode Promo (Opsional)",
        placeholder="Contoh: AUTOPASSJOSJIS",
    ).strip().upper()

    st.subheader("3. Metode Pembayaran & Persetujuan")
    metode_bayar = st.radio(
        "Pilih Metode Pembayaran",
        options=[
            "Virtual Account (BCA / Mandiri / BTN)",
            "E-Wallet (GoPay / SPay / DANA)",
            "QRIS",
            "Kartu Kredit / Debit",
        ],
        horizontal=False,
    )

    setuju_syarat = st.checkbox(
        "Saya menyatakan data yang diisi benar dan menyetujui syarat & ketentuan pembelian tiket (tiket yang sudah dibeli tidak dapat direfund)."
    )

    submitted = st.form_submit_button(
        "Pesan Tiket Sekarang", type="primary", use_container_width=True
    )

if submitted:
    errors = []

    if not nama_lengkap.strip():
        errors.append("Nama lengkap wajib diisi.")
    if "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Format alamat email tidak valid.")
    angka_wa = "".join(ch for ch in no_hp if ch.isdigit())
    if len(angka_wa) < 9:
        errors.append("Nomor WhatsApp minimal 9 digit angka.")
    if len(nik_paspor.strip()) < 6:
        errors.append("Nomor NIK / Paspor minimal 6 karakter.")

    kuota_tersedia = st.session_state.tiket_info[kategori]["kuota"]
    if jumlah_tiket > kuota_tersedia:
        errors.append(
            f"Kuota untuk kategori **{kategori}** hanya tersisa {kuota_tersedia} tiket."
        )

    if not setuju_syarat:
        errors.append("Anda harus menyetujui syarat & ketentuan terlebih dahulu.")

    if errors:
        for err in errors:
            st.error(err)
    else:
        harga_satuan = st.session_state.tiket_info[kategori]["harga"]
        subtotal = harga_satuan * int(jumlah_tiket)
        biaya_admin = BIAYA_ADMIN_PER_TIKET * int(jumlah_tiket)

        # Promo diskon (jika ada)
        diskon = int(subtotal * 0.2) if kode_promo == "AUTOPASSJOSJIS" else 0
        total_bayar = max(0, subtotal + biaya_admin - diskon)

        kode_booking = f"TIX-{uuid.uuid4().hex[:8].upper()}"
        waktu_transaksi = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        # Mengurangi kuota tiket
        st.session_state.tiket_info[kategori]["kuota"] -= int(jumlah_tiket)

        # Menyimpan ke riwayat pemesanan
        st.session_state.pemesanan.append(
            {
                "Kode Booking": kode_booking,
                "Waktu": waktu_transaksi,
                "Nama Pemesan": nama_lengkap.strip(),
                "Email": email.strip(),
                "No. WA": str(no_hp.strip()),
                "NIK/Paspor": str(nik_paspor.strip()),
                "Hari Konser": hari_konser,
                "Kategori Tiket": kategori,
                "Jumlah": int(jumlah_tiket),
                "Subtotal": subtotal,
                "Biaya Admin": biaya_admin,
                "Diskon": diskon,
                "Total": total_bayar,
                "Metode Bayar": metode_bayar,
                "Status": "Berhasil",
            }
        )

        st.success("Pemesanan berhasil dicatat! Berikut rincian pesanan Anda:")
        st.markdown(
            f"""
            - **Kode Booking:** `{kode_booking}`
            - **Waktu Transaksi:** {waktu_transaksi}
            - **Nama Pemesan:** {nama_lengkap.strip()}
            - **Jadwal & Kategori:** {hari_konser} — **{kategori}** ({int(jumlah_tiket)} tiket)
            - **Subtotal:** {format_rp(subtotal)}
            - **Biaya Admin:** {format_rp(biaya_admin)}
            - **Diskon:** -{format_rp(diskon)}
            - **Total Bayar:** **{format_rp(total_bayar)}**
            - **Metode Pembayaran:** {metode_bayar}
            """
        )

st.subheader("Daftar Riwayat Pemesanan")

if len(st.session_state.pemesanan) == 0:
    st.info(
        "Belum ada data pemesanan. Silakan lengkapi formulir di atas untuk membuat pesanan."
    )
else:
    df = pd.DataFrame(st.session_state.pemesanan, columns=KOLOM_RIWAYAT)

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
            df["Nama Pemesan"].astype(str).str.contains(cari, case=False, na=False)
            | df["Kode Booking"].astype(str).str.contains(cari, case=False, na=False)
            | df["Kategori Tiket"].astype(str).str.contains(cari, case=False, na=False)
        )
        st.dataframe(df[mask], use_container_width=True)
