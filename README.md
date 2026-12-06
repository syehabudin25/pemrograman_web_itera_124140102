# Praktikum PAW

Repository ini saya gunakan untuk menyimpan tugas dan latihan praktikum Pemrograman Aplikasi Web di Institut Teknologi Sumatera. Setiap tugas ditempatkan dalam folder sesuai pertemuan agar mudah dibuka dan diperiksa.

## Identitas

- Nama: Syehabudin
- NIM: 124140102
- Kelas praktikum: RA
- Program studi: Teknik Informatika
- Institut Teknologi Sumatera

## Daftar tugas

| Pertemuan | Materi | Tugas dan dokumentasi |
| --- | --- | --- |
| 1 | JavaScript Dasar | [Kasir & Keranjang Belanja Sederhana (Mini POS)](Syehabudin_124140102_pertemuan1/README.md) |
| 2 | JavaScript ES6+ | [Daftar Tugas Kuliah](Syehabudin_124140102_pertemuan2/README.md) |
| 3 | React | [Manajemen Buku Pribadi](Syehabudin_124140102_pertemuan3/README.md) |
| 4 | Python Dasar | [Penghitung BMI, Nilai Mahasiswa, dan Modul Matematika](Syehabudin_124140102_pertemuan4/README.md) |
| 5 | Python OOP | [Sistem Manajemen Perpustakaan Sederhana](Syehabudin_124140102_pertemuan5/README.md) |
| 6 | Pyramid Framework | [REST API Manajemen Mahasiswa dan Matakuliah](Syehabudin_124140102_pertemuan6/README.md) |
| 7 | SQLAlchemy dan Alembic | [REST API Perpustakaan (Author dan Book)](Syehabudin_124140102_pertemuan7/README.md) |

## Pertemuan 1

Tugas pada pertemuan ini adalah aplikasi kasir sederhana untuk kantin atau toko kampus. Aplikasi menggunakan HTML, CSS, dan JavaScript untuk mengelola barang, menghitung subtotal dan total belanja, memberikan diskon, serta menghitung kembalian. Keranjang disimpan menggunakan `localStorage`.

- [Folder tugas](Syehabudin_124140102_pertemuan1/)
- [Dokumentasi lengkap dan screenshot aplikasi](Syehabudin_124140102_pertemuan1/README.md)
- [Latihan modul JavaScript](Syehabudin_124140102_pertemuan1/modul/)

## Pertemuan 2

Pada pertemuan ini, saya membuat aplikasi daftar tugas kuliah menggunakan HTML, CSS, dan JavaScript ES6+. Aplikasi ini bisa digunakan untuk menambah, mengedit, menghapus, dan menandai tugas yang sudah selesai. Setiap tugas memiliki mata kuliah, tenggat waktu, prioritas, dan catatan.

Saya juga menambahkan pencarian, filter, serta ringkasan progres penyelesaian tugas. Data disimpan menggunakan `localStorage` agar tetap tersedia saat halaman dibuka kembali. Latihan materi ES6+ ditempatkan di folder `praktikum`.

- [Folder tugas](Syehabudin_124140102_pertemuan2/)
- [Dokumentasi lengkap dan screenshot aplikasi](Syehabudin_124140102_pertemuan2/README.md)
- [Latihan praktikum JavaScript ES6+](Syehabudin_124140102_pertemuan2/praktikum/)


## Cara menjalankan pertemuan 1 dan 2

1. Download atau clone repository ini, lalu buka di VS Code.
2. Pilih folder pertemuan yang ingin dijalankan.
3. Klik kanan `index.html`, lalu pilih **Open with Live Server**.

Untuk pertemuan 2, gunakan Live Server karena aplikasi memakai JavaScript modules dan mengambil data JSON. Penjelasan fitur, latihan, dan screenshot tersedia di README masing-masing pertemuan.

## Pertemuan 3

Pada pertemuan ini, saya membuat aplikasi manajemen buku pribadi menggunakan React dan Vite. Aplikasi ini bisa digunakan untuk menambah, mengedit, dan menghapus buku. Setiap buku memiliki judul, penulis, dan status (milik, baca, atau beli), dengan validasi agar kolom wajib tidak boleh kosong.

Saya juga menambahkan pencarian berdasarkan judul atau penulis, filter berdasarkan status, serta halaman statistik. Aplikasi memakai React Router untuk beberapa halaman, Context API untuk data bersama, dan custom hooks `useLocalStorage` serta `useBookStats`. Data disimpan menggunakan `localStorage` agar tetap tersedia saat halaman dibuka kembali. Pengujian dilakukan dengan 7 unit test menggunakan Vitest dan React Testing Library.

- [Folder tugas](Syehabudin_124140102_pertemuan3/)
- [Dokumentasi lengkap dan screenshot aplikasi](Syehabudin_124140102_pertemuan3/README.md)

## Cara menjalankan pertemuan 3

1. Buka terminal, lalu masuk ke folder `Syehabudin_124140102_pertemuan3`.
2. Jalankan `npm install`, kemudian `npm run dev`.
3. Buka alamat yang muncul di terminal (biasanya `http://localhost:5173/`).


## Pertemuan 4

Pada pertemuan ini, saya mengerjakan tiga program Python dasar. Program pertama menghitung BMI dari berat dan tinggi badan, lalu menentukan kategorinya dengan percabangan `if-elif-else`. Program kedua mengolah data nilai mahasiswa dalam list berisi dictionary, menghitung nilai akhir berbobot, menentukan grade, dan mencari nilai tertinggi dan terendah.

Program ketiga adalah modul `math_operations` yang berisi konstanta, rumus luas dan keliling bangun datar, serta konversi suhu. Modul ini diuji lewat `main.py` dengan dua cara impor. Latihan materi Python ditempatkan di folder `Latihan`.

- [Folder tugas](Syehabudin_124140102_pertemuan4/)
- [Dokumentasi lengkap dan screenshot program](Syehabudin_124140102_pertemuan4/README.md)
- [Latihan Python](Syehabudin_124140102_pertemuan4/Latihan/)

## Cara menjalankan pertemuan 4

1. Pastikan Python 3.8 atau lebih baru sudah terpasang.
2. Buka terminal, lalu masuk ke folder `Syehabudin_124140102_pertemuan4`.
3. Jalankan `py tugas1_bmi.py`, `py tugas2_nilai_mahasiswa.py`, atau `py main.py`.

## Pertemuan 5

Di pertemuan ini, saya membuat sistem perpustakaan sederhana memakai konsep OOP Python. Semua item di perpustakaan, yaitu buku dan majalah, diturunkan dari abstract class `LibraryItem`. Koleksinya dikelola oleh class `Library`, sedangkan class `Member` dipakai untuk anggota yang ingin meminjam dan mengembalikan item. Lewat program ini, kita bisa menambah item, melihat katalog item yang masih tersedia, mencari item dari judul atau id, dan menghitung denda keterlambatan.

Keempat pilar OOP saya terapkan di program ini. Class dipakai untuk memodelkan tiap entitas. Inheritance terlihat pada `Book` dan `Magazine` yang mewarisi `LibraryItem`. Encapsulation diterapkan lewat atribut protected dan private, serta `@property` untuk membaca datanya. Polymorphism muncul pada `get_detail()` dan `hitung_denda()`, yang diisi dengan cara berbeda oleh masing-masing subclass. Untuk latihan hands-on dan latihan mandiri, semuanya saya simpan di folder `praktikum`.

- [Folder tugas](Syehabudin_124140102_pertemuan5/)
- [Dokumentasi lengkap dan screenshot program](Syehabudin_124140102_pertemuan5/README.md)
- [Latihan Python OOP](Syehabudin_124140102_pertemuan5/praktikum/)

## Cara menjalankan pertemuan 5

1. Pastikan Python 3.10 atau lebih baru sudah terpasang.
2. Buka terminal, lalu masuk ke folder `Syehabudin_124140102_pertemuan5/tugas_perpustakaan`.
3. Jalankan `py main.py`.

## Pertemuan 6

Pada pertemuan ini, saya membuat REST API sederhana menggunakan Pyramid Framework dengan database PostgreSQL. API ini mengelola data mahasiswa dan mata kuliah, dengan operasi GET, POST, PUT, dan DELETE untuk masing-masing entitas. Struktur tabel dibuat lewat migrasi Alembic, dan data awal diisi dengan script seeding.

Validasi diterapkan pada setiap endpoint. Field wajib yang kosong menghasilkan status 400, sedangkan data yang tidak ditemukan menghasilkan status 404. Nilai `sks` dan `semester` pada mata kuliah harus lebih dari 0, dan `nim` maupun `kode_mk` harus unik.

- [Folder tugas](Syehabudin_124140102_pertemuan6/)
- [Dokumentasi lengkap dan screenshot pengujian](Syehabudin_124140102_pertemuan6/README.md)

## Cara menjalankan pertemuan 6

1. Pastikan Python 3.10 atau lebih baru dan PostgreSQL sudah terpasang.
2. Buat database `pyramid_mahasiswa`, lalu ikuti langkah instalasi dan migrasi di README pertemuan 6.
3. Buka terminal di folder `Syehabudin_124140102_pertemuan6`, lalu jalankan `pserve development.ini --reload`.
4. Server berjalan di `http://localhost:6543`.

## Pertemuan 7

Pada pertemuan ini, saya membuat REST API perpustakaan menggunakan Pyramid, SQLAlchemy, dan PostgreSQL. API ini mengelola data penulis (Author) dan buku (Book) dengan relasi one-to-many, jadi satu penulis bisa punya banyak buku dan data author ikut menampilkan daftar bukunya. Operasi GET, POST, PUT, dan DELETE tersedia untuk masing-masing entitas, dan struktur tabelnya dibuat lewat migrasi Alembic.

Validasi memakai Marshmallow, sedangkan logika bisnis dipisahkan ke service layer. Author dengan email yang sama, buku dengan ISBN yang sama, dan buku dengan author yang tidak ada akan ditolak dengan status 400, sedangkan data yang tidak ditemukan menghasilkan status 404. Pengujian dilakukan dengan 5 unit test pytest yang berjalan di SQLite.

- [Folder tugas](Syehabudin_124140102_pertemuan7/)
- [Dokumentasi lengkap dan screenshot pengujian](Syehabudin_124140102_pertemuan7/README.md)

### Cara menjalankan pertemuan 7

1. Pastikan Python 3.10 atau lebih baru dan PostgreSQL sudah terpasang.
2. Buat database `library_api_db` dan file `.env`, lalu ikuti langkah instalasi dan migrasi di README pertemuan 7.
3. Buka terminal di folder `Syehabudin_124140102_pertemuan7`, lalu jalankan `pserve development.ini --reload`.
4. Server berjalan di `http://localhost:6543`. Untuk menjalankan test, gunakan `pytest tests/test_api.py -v`.