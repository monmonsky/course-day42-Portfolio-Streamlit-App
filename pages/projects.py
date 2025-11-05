import streamlit as st

st.header("Proyek Saya")

st.markdown("Berikut adalah beberapa proyek yang pernah saya kerjakan:")

st.subheader("1. House Price Prediction System")
st.markdown("""
**Deskripsi:**
Sistem prediksi harga rumah menggunakan machine learning dengan algoritma Random Forest
dan XGBoost. Model mampu memprediksi harga rumah berdasarkan berbagai fitur seperti
luas tanah, jumlah kamar, lokasi, dan kondisi bangunan.

**Teknologi yang Digunakan:**
- Python, Pandas, Scikit-learn
- Streamlit untuk deployment
- Model: Random Forest, XGBoost

**Hasil:**
- Accuracy: 85% pada test set
- RMSE: 0.12 (normalized)
- Berhasil di-deploy dan digunakan oleh 100+ pengguna
""")

if st.button("Lihat Demo Proyek 1"):
    st.info("Demo tersedia di halaman Prediction")

st.divider()

st.subheader("2. Customer Churn Analysis")
st.markdown("""
**Deskripsi:**
Analisis dan prediksi customer churn untuk perusahaan telekomunikasi. Proyek ini
membantu perusahaan mengidentifikasi pelanggan yang berpotensi berhenti menggunakan
layanan, sehingga dapat dilakukan retensi lebih awal.

**Teknologi yang Digunakan:**
- Python, Pandas, Matplotlib
- Logistic Regression, Decision Tree
- Dashboard PowerBI

**Hasil:**
- Berhasil mengidentifikasi 78% pelanggan yang akan churn
- Meningkatkan retensi pelanggan sebesar 15%
""")

if st.button("Lihat Detail Proyek 2"):
    st.success("Dashboard dan visualisasi tersedia di internal system")

st.divider()

st.subheader("3. Sentiment Analysis for Product Reviews")
st.markdown("""
**Deskripsi:**
Sistem analisis sentimen otomatis untuk review produk e-commerce. Menggunakan
Natural Language Processing untuk mengklasifikasikan review sebagai positif,
negatif, atau netral.

**Teknologi yang Digunakan:**
- Python, NLTK, Transformers
- BERT pre-trained model
- Flask API

**Hasil:**
- Akurasi 92% dalam klasifikasi sentimen
- Memproses 10,000+ review per hari
- Terintegrasi dengan sistem CRM perusahaan
""")

if st.button("Lihat Detail Proyek 3"):
    st.success("API documentation tersedia")

st.divider()

st.info("Untuk informasi lebih lanjut tentang proyek-proyek di atas, silakan hubungi saya melalui email.")
