import streamlit as st

st.header("Tentang Saya")

st.subheader("Profil")
st.write("Nama: RF Permana")
st.write("Posisi: IT Consultant")
st.write("Email: riezafp7@gmail.com")
st.write("Lokasi: Tangerang, Indonesia")

st.subheader("Latar Belakang")
st.markdown("""
Saya adalah seorang IT Consultant dengan pengalaman dalam memberikan solusi teknologi
untuk berbagai kebutuhan bisnis. Memiliki keahlian dalam menganalisis kebutuhan sistem,
merancang arsitektur IT, dan mengimplementasikan solusi yang efektif dan efisien.

Berpengalaman dalam konsultasi pengembangan aplikasi web dan mobile, serta memberikan
rekomendasi teknologi yang tepat untuk meningkatkan produktivitas dan efisiensi operasional.
""")

st.subheader("Pendidikan")
st.write("- S1 Teknik Informatika - Universitas Bina Nusantara (2020-2025)")

st.subheader("Keahlian")

col1, col2 = st.columns(2)

with col1:
    st.write("**IT Consulting:**")
    st.write("- Business Analysis")
    st.write("- System Architecture Design")
    st.write("- Technology Strategy")
    st.write("- Digital Transformation")

    st.write("**Programming:**")
    st.write("- Python")
    st.write("- JavaScript")
    st.write("- SQL")
    st.write("- Java")

with col2:
    st.write("**Data & Analytics:**")
    st.write("- Data Analysis")
    st.write("- Machine Learning")
    st.write("- Business Intelligence")
    st.write("- Data Visualization")

    st.write("**Tools & Technologies:**")
    st.write("- Cloud Services (AWS, Azure)")
    st.write("- Database Management")
    st.write("- API Development")
    st.write("- Agile Methodology")
