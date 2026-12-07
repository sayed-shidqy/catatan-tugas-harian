# Aplikasi Web Catatan Tugas Harian (LiquidGlass Burgundy Edition)

Aplikasi web berbasis Python (Flask) dengan antarmuka modern **LiquidGlass** (Glassmorphism berlapis dengan palet warna Burgundy dan Slate Grey), animasi skeleton loading profesional, toast notification, serta arsitektur modular yang siap dikembangkan untuk tugas kuliah semester 6.

## Struktur Folder
- `app.py`: Backend Flask (Route web UI & REST API endpoints).
- `wsgi.py`: Entry point server web (mendukung environment variable `PORT`).
- `storage.py`: Lapisan penyimpanan data JSON (`data/tasks.json`, dibuat otomatis jika belum ada).
- `Procfile`: Konfigurasi start server untuk deployment (`web: gunicorn wsgi:app`).
- `requirements.txt`: Daftar dependensi produksi termasuk `gunicorn`.
- `templates/index.html`: Antarmuka HTML dengan desain LiquidGlass Burgundy.
- `static/css/style.css`: Styling UI responsif, animasi shimmer skeleton, & toast.
- `static/js/app.js`: Logika frontend, interaksi API, & pencegahan double-submit.
- `tests/test_tasks.py`: Unit test Python (`unittest`).

---

## 🚀 Cara Menjalankan Secara Lokal
1. Buat dan aktifkan virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Jalankan server:
   ```bash
   python3 wsgi.py
   ```
3. Buka browser di: `http://127.0.0.1:5000`

---

## 🌐 Panduan Deployment ke Render (Free Tier)

Karena Render menggunakan *ephemeral filesystem* (filesystem sementara) pada plan gratisnya, file data lokal `data/tasks.json` dapat ter-reset ketika server melakukan restart/redeploy. Untuk penyimpanan permanen jangka panjang (jika diperlukan), Anda dapat menghubungkan database eksternal seperti PostgreSQL.

### Langkah-Langkah Deploy ke Render:
1. **Push ke GitHub**:
   Inisialisasi git dan unggah repositori Anda ke GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Catatan Tugas Harian LiquidGlass Burgundy"
   # Buat repository baru di GitHub, lalu hubungkan dan push:
   git remote add origin <URL_REPOSITORY_GITHUB_ANDA>
   git branch -M main
   git push -u origin main
   ```
2. **Buat Web Service Baru di Render**:
   - Login ke [Render Dashboard](https://dashboard.render.com/).
   - Klik tombol **New +** di sudut kanan atas, lalu pilih **Web Service**.
   - Hubungkan akun GitHub Anda dan pilih repository proyek ini.
3. **Konfigurasi Build & Start**:
   - **Name**: `catatan-tugas-harian` (atau bebas sesuai keinginan)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn wsgi:app`
   - Pilih instance type: **Free**
4. **Deploy & Akses di HP**:
   - Klik **Create Web Service**.
   - Tunggu proses build selesai (biasanya 1–2 menit).
   - Setelah status berubah menjadi **Live**, Anda akan mendapatkan URL publik (contoh: `https://catatan-tugas-harian.onrender.com`).
   - Buka URL tersebut di browser HP Anda kapan saja dan di mana saja meskipun laptop dimatikan!

