# Catatan Sumber BPS (digali 3 Desember 2026)

## Status unduhan PDF: GAGAL dari VM ini (pola blokir yang sama seperti data.jakarta.go.id dan unduhan BPS sebelumnya)

Percobaan yang dilakukan:
1. Halaman publikasi Statistik E-Commerce 2024 di www.bps.go.id: curl mendapat HTTP 403; pola lama /publication/ menutup koneksi (000).
2. API webapi.bps.go.id: membutuhkan API key ("Missing required parameter: key").
3. Tautan unduh resmi format web-api.bps.go.id/download.php?f=<token> untuk Statistik eCommerce 2022/2023 dan Statistik eCommerce 2022 ditemukan lewat indeks mesin pencari, tetapi server web-api.bps.go.id menutup koneksi dari VM ini (RemoteDisconnected / 000) pada semua percobaan, termasuk token yang sudah di-URL-encode.
4. Yang BERHASIL dijangkau dari VM: webapi.bps.go.id/cover.php (gambar sampul, HTTP 200), jadi blokirnya spesifik per layanan, bukan seluruh domain.

## Cara angka diperoleh (semua dari domain/saluran resmi BPS)

- Teks lengkap PDF Statistik eCommerce 2022/2023 (No. Publikasi 06300.2314, xx + 144 halaman, September 2023; data Survei eCommerce 2023 untuk aktivitas tahun 2022) terbaca lewat cache perayap dari URL resmi BPS:
  https://web-api.bps.go.id/download.php?f=usH+/fs9k7POX+N8dgZGwHdoQU5GQllCU2RQTG93OWZ0a1JiT2JyRzFzSnJud2V5UE42S2FuYlQycEVOQ0ZldkdYK1F3Y2ZIWmg5Vm5Bblhaa05JVFhONUlnTytkRGFxM2taZm1sM285clk0N0tWcytmOEtqcDFPQU1VanZSK0FnQk9DSThBUFFnMXFOY1drclZxL29TZTRXNVQ4THdDcEZZY0l2OEFlY3dxeFF2SUxFVEo5bHBqQnJiUi9vMlFGMXdxSmg3U1VaMUVoK1IzZ2w1ZTFsRzJJcEhZRVFCaStheFVpRXN0OVpaSkRPTXNWMDJJTUYvRWRDYVE4NzJva2lFZjErYnlZYzRHRE12VTY=
  Angka 2022 dalam CSV berasal langsung dari teks PDF ini (narasi Bab 1 dan Tabel 35/36).
- Statistik E-Commerce 2024 (rilis 28 November 2025): PDF-nya sendiri belum berhasil dibuka (tautan unduhnya tidak muncul di indeks pencari dan situsnya memblokir VM). Angkanya diverifikasi dari ringkasan resmi BPS di Instagram @bps_statistics (carousel 26 dan 29 Desember 2025, catatan sumber "Publikasi BPS, 28 November 2025"), artikel jurnal West Science Interdisciplinary Studies Vol. 4 No. 11 (November 2026) yang mengutip publikasi, Databoks Katadata 3 Desember 2025, dan berita Lensahukum/Mediakompeten/Suaragarut yang mengutip langsung isi publikasi.
- Halaman resmi publikasi 2024: https://www.bps.go.id/id/publication/2025/11/28/647323224ecc656c2933571b/statistik-e-commerce-2024.html

## Publikasi pasar tradisional BPS yang teridentifikasi

1. Profil Pasar Tradisional, Pusat Perbelanjaan, dan Toko Modern Tahun 2018 (Survei Profil Pasar 2018).
2. Direktori Pasar Tradisional dan Pusat Perbelanjaan 2017 (No. Publikasi 06130.1801, Februari 2018, vi + 552 halaman).
3. Direktori Pasar dan Pusat Perdagangan 2020, Buku I dan II (Nomor Katalog 1305117, rilis 2 Februari 2021), direktori terbaru, memuat profil per provinsi termasuk jumlah pedagang. PDF-nya tunduk pada blokir unduhan yang sama.

## Koreksi penting soal angka 15,79%

Beberapa artikel berita sindikasi menulis "nilai transaksi kanal non-marketplace Rp203,58 triliun = 15,79%". Itu tertukar: menurut ringkasan resmi BPS dan jurnal yang mengutip publikasinya, 15,79% adalah pangsa MARKETPLACE dari nilai transaksi; non-marketplace 84,21%. Rp203,58 triliun adalah 15,79% dari total Rp1.288,93 triliun, yaitu nilai lewat marketplace.
