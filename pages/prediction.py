import streamlit as st
import pandas as pd
import pickle
import os

st.header("House Price Prediction")

st.markdown("""
Upload file CSV yang berisi data rumah untuk mendapatkan prediksi harga.
Format file harus memiliki kolom berikut:
- OverallQual: Kualitas keseluruhan (1-10)
- GrLivArea: Luas area (sq ft)
- GarageCars: Kapasitas mobil di garasi (0-4)
- TotalBsmtSF: Luas basement (sq ft)
- FullBath: Jumlah kamar mandi (1-4)
- YearBuilt: Tahun dibangun
- TotRmsAbvGrd: Total ruangan di atas ground
""")

# Option untuk download sample data
st.subheader("Download Sample Data")
sample_file_path = "data/sample_data.csv"

if os.path.exists(sample_file_path):
    sample_df = pd.read_csv(sample_file_path)
    sample_download = sample_df.head(10).drop('SalePrice', axis=1)

    csv = sample_download.to_csv(index=False)
    st.download_button(
        label="Download Sample CSV",
        data=csv,
        file_name="sample_house_data.csv",
        mime="text/csv"
    )

st.divider()

# Upload file
st.subheader("Upload Data untuk Prediksi")
uploaded_file = st.file_uploader("Pilih file CSV", type=['csv'])

if uploaded_file is not None:
    try:
        # Baca file
        df = pd.read_csv(uploaded_file)

        st.write("Preview Data:")
        st.dataframe(df.head())

        # Validasi kolom
        required_columns = ['OverallQual', 'GrLivArea', 'GarageCars',
                          'TotalBsmtSF', 'FullBath', 'YearBuilt', 'TotRmsAbvGrd']

        missing_columns = [col for col in required_columns if col not in df.columns]

        if missing_columns:
            st.error(f"Kolom yang hilang: {', '.join(missing_columns)}")
        else:
            st.success("Validasi data berhasil. Semua kolom tersedia.")

            # Button untuk prediksi
            if st.button("Mulai Prediksi"):
                with st.spinner("Sedang melakukan prediksi..."):
                    # Load model
                    model_path = "models/house_price_model.pkl"

                    if os.path.exists(model_path):
                        with open(model_path, 'rb') as f:
                            model = pickle.load(f)

                        # Prepare data
                        X = df[required_columns]

                        # Prediksi
                        predictions = model.predict(X)

                        # Tambahkan hasil ke dataframe
                        result_df = df.copy()
                        result_df['Predicted_Price'] = predictions
                        result_df['Predicted_Price'] = result_df['Predicted_Price'].round(2)

                        st.subheader("Hasil Prediksi")
                        st.dataframe(result_df)

                        # Statistik prediksi
                        col1, col2, col3 = st.columns(3)

                        with col1:
                            st.metric("Rata-rata Harga", f"${predictions.mean():,.2f}")

                        with col2:
                            st.metric("Harga Tertinggi", f"${predictions.max():,.2f}")

                        with col3:
                            st.metric("Harga Terendah", f"${predictions.min():,.2f}")

                        # Download hasil
                        st.subheader("Download Hasil")
                        csv_result = result_df.to_csv(index=False)
                        st.download_button(
                            label="Download Hasil Prediksi (CSV)",
                            data=csv_result,
                            file_name="prediction_results.csv",
                            mime="text/csv"
                        )

                    else:
                        st.error("Model tidak ditemukan. Jalankan train_model.py terlebih dahulu.")

    except Exception as e:
        st.error(f"Error saat membaca file: {str(e)}")

else:
    st.info("Silakan upload file CSV untuk memulai prediksi.")
