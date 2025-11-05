import streamlit as st

st.set_page_config(
    page_title="My Portfolio with Streamlit",
    page_icon="📊",
    layout="wide"
)

st.title("My Portfolio with Streamlit")

st.markdown("""
Selamat datang di portfolio saya. Aplikasi ini menampilkan informasi tentang saya,
proyek-proyek yang pernah saya kerjakan, serta implementasi machine learning untuk
prediksi harga rumah dengan visualisasi data dan performa model.
""")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Pilih Halaman:", ["Home", "About Me", "Projects", "Prediction", "Visualization"])

if page == "Home":
    st.header("Welcome")
    st.write("Gunakan sidebar di sebelah kiri untuk navigasi ke halaman yang berbeda.")

    st.subheader("Fitur yang Tersedia:")
    st.write("- About Me: Informasi tentang saya")
    st.write("- Projects: Daftar proyek yang pernah dikerjakan")
    st.write("- Prediction: Upload data dan prediksi harga rumah")
    st.write("- Visualization: Visualisasi data dan performa model")

elif page == "About Me":
    exec(open("pages/about.py").read())

elif page == "Projects":
    exec(open("pages/projects.py").read())

elif page == "Prediction":
    exec(open("pages/prediction.py").read())

elif page == "Visualization":
    exec(open("pages/visualization.py").read())
