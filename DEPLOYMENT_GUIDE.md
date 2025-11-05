# Panduan Deploy ke Streamlit Cloud

## Langkah 1: Persiapan GitHub

### 1.1 Inisialisasi Git Repository
```bash
cd "/Users/rizafpermana/Course/Day 42 - Portofolio Building with Streamlit/Assigment"
git init
git add .
git commit -m "Initial commit: Portfolio Streamlit app"
```

### 1.2 Buat Repository di GitHub
1. Buka https://github.com
2. Login ke akun GitHub Anda
3. Klik tombol "+" di pojok kanan atas
4. Pilih "New repository"
5. Beri nama repository (contoh: `portfolio-streamlit`)
6. Pilih "Public" (agar bisa di-deploy gratis)
7. Jangan centang "Initialize with README" (karena sudah ada)
8. Klik "Create repository"

### 1.3 Push ke GitHub
```bash
# Ganti URL dengan repository Anda
git remote add origin https://github.com/username-anda/portfolio-streamlit.git
git branch -M main
git push -u origin main
```

## Langkah 2: Deploy ke Streamlit Cloud

### 2.1 Akses Streamlit Cloud
1. Buka https://share.streamlit.io/
2. Klik "Sign in" atau "Get started"
3. Login menggunakan akun GitHub Anda
4. Berikan akses yang diperlukan

### 2.2 Deploy Aplikasi
1. Setelah login, klik "New app"
2. Pilih repository: `username-anda/portfolio-streamlit`
3. Pilih branch: `main`
4. Pilih file: `app.py`
5. Klik "Deploy!"

### 2.3 Tunggu Proses Deploy
- Streamlit Cloud akan otomatis:
  - Install dependencies dari `requirements.txt`
  - Menjalankan `models/train_model.py` (jika diperlukan)
  - Deploy aplikasi

### 2.4 Aplikasi Siap
- Setelah selesai, Anda akan mendapat URL seperti:
  - `https://username-anda-portfolio-streamlit-app-xxxxx.streamlit.app/`
- URL ini bisa dibagikan ke siapa saja

## Langkah 3: Update Aplikasi

Jika Anda melakukan perubahan pada kode:

```bash
git add .
git commit -m "Update: deskripsi perubahan"
git push
```

Streamlit Cloud akan otomatis re-deploy aplikasi Anda.

## Tips

1. **Pastikan file model sudah ada:**
   - Jalankan `python models/train_model.py` sebelum push
   - Atau buat script yang otomatis train model saat deploy

2. **Cek Logs jika ada error:**
   - Di dashboard Streamlit Cloud, klik aplikasi Anda
   - Klik "Manage app" > "Logs"

3. **Custom Domain (Opsional):**
   - Di settings, Anda bisa set custom URL

## Alternatif: Deploy Lokal untuk Testing

Jika ingin test deploy lokal terlebih dahulu:

```bash
# Install dependencies
pip install -r requirements.txt

# Train model
python models/train_model.py

# Jalankan aplikasi
streamlit run app.py
```

Aplikasi akan buka di: http://localhost:8501

## Troubleshooting

**Error: Module not found**
- Pastikan semua package ada di `requirements.txt`

**Error: Model file not found**
- Jalankan `python models/train_model.py` dulu
- Atau commit file `.pkl` ke repository

**Error: Memory limit exceeded**
- Streamlit Cloud gratis punya limit 1GB RAM
- Optimalkan model atau gunakan model lebih kecil

## Dokumentasi Resmi

- Streamlit Cloud: https://docs.streamlit.io/streamlit-community-cloud
- GitHub: https://docs.github.com/
