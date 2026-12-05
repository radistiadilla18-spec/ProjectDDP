import streamlit as st

st.set_page_config(
    page_title="AutoPass Ticket",
    page_icon="🎟️",
    layout="wide",
)

import streamlit as st

st.set_page_config(
    page_title="AutoPass Ticket",
    page_icon="🎟️",
    layout="wide",
)

if "riwayat_pesanan" not in st.session_state:
    st.session_state.riwayat_pesanan = []

halaman_dashboard = st.Page("dashboard.py", title="Dashboard", icon="🏠", default=True)
halaman_form = st.Page("form.py", title="Pesan Tiket", icon="🎵")
halaman_riwayat = st.Page("riwayatpesanan.py", title="Riwayat Pemesanan", icon="🧾")
halaman_admin = st.Page("crew.py", title="Crew", icon="👥")

pg = st.navigation({
    "Pilih Menu": [
        halaman_dashboard,
        halaman_form,
        halaman_riwayat,
        halaman_admin,
    ]
})

pg.run()