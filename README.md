# My Portfolio with Streamlit

Aplikasi portfolio berbasis web menggunakan Streamlit yang menampilkan informasi personal, proyek-proyek, dan implementasi machine learning untuk prediksi harga rumah.

## Fitur Aplikasi

1. **Home** - Halaman utama dengan navigasi
2. **About Me** - Informasi profil, pendidikan, dan keahlian
3. **Projects** - Daftar proyek yang pernah dikerjakan
4. **Prediction** - Upload data dan prediksi harga rumah menggunakan ML model
5. **Visualization** - Visualisasi data dan performa model

## Struktur Project

```
Assigment/
├── app.py                          # File utama aplikasi
├── requirements.txt                # Dependencies
├── README.md                       # Dokumentasi
├── pages/                          # Halaman-halaman aplikasi
│   ├── about.py                   # Halaman About Me
│   ├── projects.py                # Halaman Projects
│   ├── prediction.py              # Halaman Prediction
│   └── visualization.py           # Halaman Visualization
├── models/                         # Model dan training script
│   ├── train_model.py             # Script untuk training model
│   ├── house_price_model.pkl      # Trained model
│   └── model_metrics.pkl          # Metrics model
├── data/                           # Dataset
│   └── sample_data.csv            # Sample data
└── images/                         # Folder untuk gambar
```

## Instalasi

### 1. Clone atau download repository ini

### 2. Buat Virtual Environment

**Untuk macOS/Linux:**
```bash
# Buat virtual environment
python3 -m venv venv

# Aktifkan virtual environment
source venv/bin/activate
```

**Untuk Windows:**
```bash
# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
venv\Scripts\activate
```

Setelah virtual environment aktif, Anda akan melihat `(venv)` di awal command prompt Anda.

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Train model (jika belum ada):
```bash
python models/train_model.py
```

### 5. Untuk keluar dari virtual environment:
```bash
deactivate
```

## Cara Menjalankan

Jalankan aplikasi dengan perintah:

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada alamat: http://localhost:8501

## Cara Menggunakan

### Prediction Page
1. Buka halaman "Prediction" melalui sidebar
2. Download sample CSV jika diperlukan
3. Upload file CSV dengan kolom:
   - OverallQual: Kualitas keseluruhan (1-10)
   - GrLivArea: Luas area (sq ft)
   - GarageCars: Kapasitas mobil di garasi (0-4)
   - TotalBsmtSF: Luas basement (sq ft)
   - FullBath: Jumlah kamar mandi (1-4)
   - YearBuilt: Tahun dibangun
   - TotRmsAbvGrd: Total ruangan
4. Klik "Mulai Prediksi"
5. Download hasil prediksi

### Visualization Page
1. Buka halaman "Visualization"
2. Pilih tipe visualisasi:
   - Data Distribution: Melihat distribusi data per kolom
   - Feature Correlation: Korelasi antar fitur
   - Model Performance: Metrik performa model
   - Feature Importance: Pentingnya setiap fitur

## Teknologi yang Digunakan

- Python 3.8+
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## Model Machine Learning

Model yang digunakan adalah Random Forest Regressor dengan performa:
- Test R² Score: ~0.92
- Test RMSE: ~26,000
- Features: 7 fitur utama

## Deployment

Untuk deploy ke Streamlit Cloud:

1. Push code ke GitHub repository
2. Buka https://share.streamlit.io/
3. Connect dengan GitHub repository
4. Deploy aplikasi

## Catatan

- Pastikan semua dependencies terinstall dengan benar
- Model sudah ter-train sebelum menjalankan prediction
- File CSV harus sesuai format yang ditentukan

## Kontak

Email: riza.permana@email.com
LinkedIn: [Profile LinkedIn Anda]
