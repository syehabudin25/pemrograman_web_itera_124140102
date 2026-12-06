# Basis Data dengan SQLAlchemy, Alembic, dan Pyramid
 
## Identitas
 
- Nama: Syehabudin
- NIM: 124140102
- Kelas praktikum: RA
- Pertemuan: 7
 
## Deskripsi program
 
Di tugas ini saya membuat REST API sederhana untuk perpustakaan (LibraryAPI) dengan Python Pyramid. API-nya mengelola dua data yang saling berhubungan, yaitu penulis (`Author`) dan buku (`Book`). Database yang dipakai PostgreSQL, ditulis dengan SQLAlchemy, dan strukturnya dikelola lewat migrasi Alembic.
 
### 1. Relasi model `Author` dan `Book`
 
Satu penulis bisa punya banyak buku, jadi relasinya one-to-many. Tabel `books` punya kolom `author_id` sebagai foreign key ke `authors.id`, dan kedua model saling terhubung lewat `relationship` dengan `back_populates`.
 
- `models/author.py` berisi model `Author` dengan kolom `name` dan `email` (email tidak boleh sama). Kalau seorang author dihapus, buku-bukunya ikut terhapus (`cascade='all, delete-orphan'`).
- `models/book.py` berisi model `Book` dengan kolom `title`, `isbn` (unik), `price`, dan `author_id`.
- `models/base.py` berisi `BaseModel` yang menyediakan kolom `id`, `created_at`, dan `updated_at` untuk semua model. Waktunya disimpan dalam UTC.
 
Saat data author diminta, daftar bukunya ikut tampil di dalam responsnya (memakai `Nested` dari Marshmallow).
 
### 2. Validasi, service layer, dan endpoint
 
Kode dipisah menjadi tiga bagian supaya rapi:
 
- `schemas/` memeriksa data yang masuk dan keluar memakai Marshmallow.
- `services/` menampung logika bisnis, misalnya mengecek apakah author-nya ada, atau apakah email dan ISBN sudah pernah didaftarkan.
- `views/` berisi endpoint CRUD untuk `authors` dan `books`. Views hanya memanggil service, jadi tidak ada logika bisnis di dalamnya.
 
Endpoint yang tersedia:
 
| Method | Endpoint | Fungsi | Status |
|---|---|---|---|
| GET | `/api/v1/authors` | Daftar author beserta bukunya | 200 |
| POST | `/api/v1/authors` | Tambah author | 201 |
| GET | `/api/v1/authors/{id}` | Detail author | 200 |
| PUT | `/api/v1/authors/{id}` | Ubah author | 200 |
| DELETE | `/api/v1/authors/{id}` | Hapus author | 204 |
| GET | `/api/v1/books` | Daftar buku | 200 |
| POST | `/api/v1/books` | Tambah buku | 201 |
| GET | `/api/v1/books/{id}` | Detail buku | 200 |
| PUT | `/api/v1/books/{id}` | Ubah buku | 200 |
| DELETE | `/api/v1/books/{id}` | Hapus buku | 204 |
 
Kalau data yang dikirim tidak valid, API membalas dengan status `400`. Kalau datanya tidak ditemukan, balasannya `404`.
 
### 3. Migrasi dan pengujian
 
Tabel `authors` dan `books` dibuat lewat migrasi Alembic di folder `alembic/`, jadi tidak perlu membuat tabel secara manual.
 
Untuk pengujian, ada 5 unit test pytest di `tests/test_api.py`. Test-nya mencakup tambah dan daftar author, penolakan email yang sama, tambah buku dan lihat detailnya, penolakan buku dengan author yang tidak ada, serta ubah dan hapus buku. Test berjalan di SQLite (lewat `testing.ini`), jadi data di PostgreSQL tidak ikut berubah.

## Cara menjalankan
 
Sebelum mulai, pastikan Python 3.10 sampai 3.13, PostgreSQL, dan Git sudah terpasang. Semua perintah di bawah dijalankan di folder ini.
 
**1. Instalasi**
 
```bash
python -m venv venv
venv\Scripts\activate
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31,<2.1" psycopg2-binary python-dotenv "marshmallow>=3.19.0,<4.0.0"
```
 
**2. Konfigurasi `.env`**
 
Buat file `.env` di folder yang sama dengan `development.ini`, lalu isi dengan:
 
```ini
DB_USER=postgres
DB_PASSWORD=password_postgres_anda
DB_HOST=localhost
DB_PORT=5432
DB_NAME=library_api_db
```
 
Ganti `password_postgres_anda` dengan password PostgreSQL di komputermu. Setelah itu buat databasenya:
 
```bash
psql -U postgres -h localhost -c "CREATE DATABASE library_api_db;"
```
 
**3. Migrasi Alembic**
 
```bash
alembic -c development.ini upgrade head
```
 
**4. Seeding data awal (opsional)**
 
```bash
initialize_library_api_db development.ini
```
 
**5. Menjalankan server**
 
```bash
pserve development.ini
```
 
Server akan aktif di `http://localhost:6543`.
 
**6. Menjalankan test**
 
```bash
pytest tests/test_api.py -v
```
 
## Screenshot hasil eksekusi
 
### Migrasi database `alembic upgrade head`
Hasil `\dt` di PostgreSQL menunjukkan tabel `alembic_version`, `authors`, dan `books` sudah ada:
![Hasil migrasi](docs/migrasi.png)
 
### Tambah author `POST /api/v1/authors`
![Hasil POST author](docs/post-author.png)
 
### Daftar author `GET /api/v1/authors`
Tiap author menampilkan daftar bukunya:
![Hasil GET authors](docs/get-authors.png)
 
### Tambah buku `POST /api/v1/books`
![Hasil POST book](docs/post-book.png)
 
### Detail buku `GET /api/v1/books/{id}`
![Hasil GET book](docs/get-book.png)
 
### Ubah buku `PUT /api/v1/books/{id}`
Harga buku berubah menjadi 115000:
![Hasil PUT book](docs/put-book.png)
 
### Relasi Author dan Book `GET /api/v1/authors/{id}`
Buku yang tadi diubah muncul di dalam data author-nya:
![Hasil relasi](docs/relasi.png)
 
### Hapus buku `DELETE /api/v1/books/{id}`
Server membalas `204 No Content`, dan saat bukunya dicari lagi hasilnya `Not found`:
![Hasil DELETE book](docs/delete-book.png)
 
### Validasi gagal
Buku dengan `author_id` yang tidak ada ditolak, begitu juga author dengan email yang sudah terdaftar:
![Hasil validasi](docs/validasi.png)
 
### Unit test `pytest`
Kelima test lolos:
![Hasil pytest](docs/pytest.png)
 