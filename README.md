# 🏛️ FlexSpace — Platform Manajemen Ruang Meeting & Coworking

**FlexSpace** adalah aplikasi berbasis web yang dirancang untuk memudahkan pemesanan ruang kerja secara real-time. Proyek ini dikembangkan sebagai tugas akhir semester (UAS) untuk mata kuliah **Proyek Perangkat Lunak**.

Aplikasi ini menonjolkan fitur cerdas berupa validasi jadwal otomatis untuk mencegah tumpang tindih waktu (_anti-conflict scheduling_) dan manajemen harga dinamis.

---

## 🎯 Identitas Mahasiswa

- **Nama:** Firah Maulida
- **NPM:** 2308107010034
- **Mata Kuliah:** Proyek Perangkat Lunak
- **Program Studi:** Informatika
- **Instansi:** Universitas Syiah Kuala

---

## ✨ Fitur Utama

### 🌐 Sisi Pengguna (Public)

- **Landing Page Modern:** Desain premium dengan navigasi yang intuitif.
- **Katalog Ruangan Dinamis:** Menampilkan data ruangan, lokasi, kapasitas, dan harga langsung dari database.
- **Sistem Booking Cerdas:** Pengguna dapat memesan ruangan tanpa perlu login.
- **Validasi Anti-Bentrok:** Sistem akan menolak pemesanan secara otomatis jika jam yang dipilih sudah dipesan oleh orang lain.
- **Cek Status Booking:** Pengguna dapat memantau status pesanan (Pending/Confirmed/Cancelled) melalui nomor HP.

### 🔐 Sisi Admin (Dashboard)

- **Dashboard Eksklusif:** Hanya dapat diakses oleh admin melalui sistem autentikasi Django.
- **Manajemen CRUD:** Admin memiliki kontrol penuh untuk menambah, mengubah, atau menghapus data ruangan.
- **Manajemen Transaksi:** Verifikasi pesanan masuk dan mengubah status booking.
- **Perhitungan Otomatis:** Sistem menghitung total biaya sewa secara otomatis berdasarkan durasi waktu yang dipilih pengguna.

---

## 🛠️ Teknologi yang Digunakan

- **Core Framework:** Python 3.12 & Django 5.x
- **Frontend:** HTML5, CSS3, Bootstrap 5, FontAwesome Icons
- **Database:** SQLite (Default Django)
- **Library Tambahan:** Pillow (Manajemen Gambar)

---

## 🚀 Panduan Instalasi & Menjalankan Project

Ikuti langkah-langkah berikut untuk menjalankan FlexSpace di lingkungan lokal Anda:

### 1. Persiapan

Pastikan Python sudah terinstall di sistem Anda. Kemudian, clone repository ini atau unduh file ZIP-nya.

### 2. Instalasi Library

Buka terminal/command prompt di folder project, lalu jalankan:

```bash
pip install django pillow
```

### 3. Setup Database

Lakukan migrasi database agar struktur tabel terbentuk:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Membuat Akun Admin

Jika Anda ingin mengakses dashboard admin, buat akun superuser:

```bash
python manage.py createsuperuser
```

_(Ikuti instruksi di terminal untuk mengisi username dan password)_

### 5. Menjalankan Server

Jalankan perintah berikut:

```bash
python manage.py runserver
```

Akses aplikasi di browser melalui alamat: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📂 Struktur Folder Utama

````text
projek_final/
├── booking/                # App utama aplikasi
│   ├── migrations/         # Log perubahan database
│   ├── static/             # File CSS, JS, dan Gambar statis
│   ├── templates/          # File HTML (Home, Katalog, Form, dll)
│   ├── admin.py            # Konfigurasi Dashboard Admin
│   ├── models.py           # Struktur Database & Logika Validasi
│   └── views.py            # Logika Pemrosesan Data & Routing
├── flexspace_project/      # Konfigurasi utama Django
├── media/                  # Folder penyimpanan upload foto ruangan
├── manage.py               # Script eksekusi Django
└── db.sqlite3              # Database SQLite
---

### Tips Setelah Copy:
1.  **Gambar:** Jika kamu punya screenshot aplikasi yang bagus, kamu bisa mengunggahnya ke folder `static/img/` lalu menambahkannya di README pakai kode `![Alt Text](link-gambar)`.
2.  **GitHub:** Setelah file ini dibuat, jangan lupa lakukan `git add README.md`, `git commit -m "Add README"`, lalu `git push`. Nanti halaman GitHub kamu akan otomatis terlihat sangat profesional.

Semoga sukses pengumpulannya, Firah! Proyek ini sudah sangat layak untuk dapat nilai tinggi.Ini adalah file `README.md` yang lengkap dan profesional untuk proyek **FlexSpace**. File ini dirancang agar dosen atau asisten laboratorium dapat menjalankan aplikasi kamu dengan mudah, sekaligus menonjolkan fitur-fitur "Pro" yang sudah kamu buat.

Silakan buat file baru bernama **`README.md`** di folder utama proyekmu (`projek_final`) dan copy-paste kode di bawah ini:

---

```markdown
# 🏛️ FlexSpace — Platform Manajemen Ruang Meeting & Coworking

**FlexSpace** adalah aplikasi berbasis web yang dirancang untuk memudahkan pemesanan ruang kerja secara real-time. Proyek ini dikembangkan sebagai tugas akhir semester (UAS) untuk mata kuliah **Proyek Perangkat Lunak**.

Aplikasi ini menonjolkan fitur cerdas berupa validasi jadwal otomatis untuk mencegah tumpang tindih waktu (*anti-conflict scheduling*) dan manajemen harga dinamis.

---

## 🎯 Identitas Mahasiswa
- **Nama:** Firah Maulida
- **NPM:** 2308107010034
- **Mata Kuliah:** Proyek Perangkat Lunak
- **Program Studi:** Informatika
- **Instansi:** Universitas Syiah Kuala

---

## ✨ Fitur Utama

### 🌐 Sisi Pengguna (Public)
- **Landing Page Modern:** Desain premium dengan navigasi yang intuitif.
- **Katalog Ruangan Dinamis:** Menampilkan data ruangan, lokasi, kapasitas, dan harga langsung dari database.
- **Sistem Booking Cerdas:** Pengguna dapat memesan ruangan tanpa perlu login.
- **Validasi Anti-Bentrok:** Sistem akan menolak pemesanan secara otomatis jika jam yang dipilih sudah dipesan oleh orang lain.
- **Cek Status Booking:** Pengguna dapat memantau status pesanan (Pending/Confirmed/Cancelled) melalui nomor HP.

### 🔐 Sisi Admin (Dashboard)
- **Dashboard Eksklusif:** Hanya dapat diakses oleh admin melalui sistem autentikasi Django.
- **Manajemen CRUD:** Admin memiliki kontrol penuh untuk menambah, mengubah, atau menghapus data ruangan.
- **Manajemen Transaksi:** Verifikasi pesanan masuk dan mengubah status booking.
- **Perhitungan Otomatis:** Sistem menghitung total biaya sewa secara otomatis berdasarkan durasi waktu yang dipilih pengguna.

---

## 🛠️ Teknologi yang Digunakan
- **Core Framework:** Python 3.12 & Django 5.x
- **Frontend:** HTML5, CSS3, Bootstrap 5, FontAwesome Icons
- **Database:** SQLite (Default Django)
- **Library Tambahan:** Pillow (Manajemen Gambar)

---

## 🚀 Panduan Instalasi & Menjalankan Project

Ikuti langkah-langkah berikut untuk menjalankan FlexSpace di lingkungan lokal Anda:

### 1. Persiapan
Pastikan Python sudah terinstall di sistem Anda. Kemudian, clone repository ini atau unduh file ZIP-nya.

### 2. Instalasi Library
Buka terminal/command prompt di folder project, lalu jalankan:
```bash
pip install django pillow
````

### 3. Setup Database

Lakukan migrasi database agar struktur tabel terbentuk:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Membuat Akun Admin

Jika Anda ingin mengakses dashboard admin, buat akun superuser:

```bash
python manage.py createsuperuser
```

_(Ikuti instruksi di terminal untuk mengisi username dan password)_

### 5. Menjalankan Server

Jalankan perintah berikut:

```bash
python manage.py runserver
```

Akses aplikasi di browser melalui alamat: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 📂 Struktur Folder Utama

```text
projek_final/
├── booking/                # App utama aplikasi
│   ├── migrations/         # Log perubahan database
│   ├── static/             # File CSS, JS, dan Gambar statis
│   ├── templates/          # File HTML (Home, Katalog, Form, dll)
│   ├── admin.py            # Konfigurasi Dashboard Admin
│   ├── models.py           # Struktur Database & Logika Validasi
│   └── views.py            # Logika Pemrosesan Data & Routing
├── flexspace_project/      # Konfigurasi utama Django
├── media/                  # Folder penyimpanan upload foto ruangan
├── manage.py               # Script eksekusi Django
└── db.sqlite3              # Database SQLite
```
