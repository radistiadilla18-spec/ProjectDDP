import streamlit as st

st.title("Daftar Crew AutoPass Ticketing Consert")
st.write("Daftar pengurus di balik website Autopass Ticketing Consert.")
st.divider()

# Data daftar crew
daftar_crew = [
    {
        "nama": "Raisya",
        "peran": "Leader",
        "instagram": "@seinryuu"
    },
    {
        "nama": "Aisyah",
        "peran": "Developer",
        "instagram": "@qnt.syah"
    },
    {
        "nama": "Radisti",
        "peran": "Developer",
        "instagram": "@radistti"
    },
    {
        "nama": "Haikal",
        "peran": "IT Support",
        "instagram": "@hhaikalll._"
    },
]


cols = st.columns(2)

for index, crew in enumerate(daftar_crew):
    with cols[index % 2]:
        with st.container(border=True):
            st.subheader(f"{crew['nama']}")
            st.caption(f"**Role:** {crew['peran']}")
            st.markdown(f"Instagram: `{crew['instagram']}`")