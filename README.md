# Marketplace Merah Putih: Kritik Berbasis Data untuk Kemajuan UMKM dan Pasar Tradisional

Project ini menguji rencana pemerintah menghadirkan Marketplace Merah Putih dengan data. Tulisan utamanya adalah kritik yang konstruktif: bukan menolak negara hadir untuk UMKM, melainkan memeriksa apakah obat yang ditawarkan menjawab penyakit yang sebenarnya diderita UMKM dan pasar tradisional.

Seluruh angka di project ini berasal dari berkas data yang digali dari sumber terpublikasi, disimpan di `data_clean/`, dan didokumentasikan asal usulnya di `data_raw/`. Grafik di `charts/` digambar dari berkas berkas tersebut oleh `analysis.py`, dan alur yang sama tersedia dalam bentuk notebook di `notebook.ipynb` serta dashboard Power BI di folder `powerbi/`.

## 1. Rencana dan klaim pemerintah

Pada 2 Desember 2026, Menteri UMKM Maman Abdurrahman mengumumkan rencana membentuk Marketplace Merah Putih, sebuah lokapasar yang dibangun dengan investasi dalam negeri melalui Danantara, sebagai tindak lanjut arahan Presiden. Fondasinya adalah PaDi UMKM, platform pengadaan digital milik ekosistem BUMN yang dikelola Telkom, yang akan ditarik dan ditransformasikan dari layanan business to business menjadi marketplace yang juga melayani konsumen.

Alasan resmi yang disampaikan pemerintah adalah beban biaya. UMKM disebut terbebani biaya operasional, pemasaran, dan administrasi platform yang tinggi di marketplace yang ada, sehingga negara perlu menghadirkan platform dengan biaya layanan yang lebih ringan. Tiga fokus kebijakan Kementerian UMKM untuk 2027 adalah legalitas usaha, akses pembiayaan, dan perluasan akses pasar, dan marketplace baru ini ditempatkan sebagai jawaban untuk fokus ketiga.

Kritik dalam project ini menguji satu hal sederhana: apakah diagnosis biaya platform itu cocok dengan data, dan apakah marketplace baru adalah jawaban yang paling dibutuhkan UMKM dan pasar tradisional.

## 2. Temuan BPS: diagnosis yang tidak cocok

BPS menanyakan langsung kepada pelaku usaha apa kendala terbesar mereka, lewat Survei eCommerce yang diterbitkan sebagai Statistik eCommerce 2022/2023 dan Statistik E-Commerce 2024. Jawabannya konsisten di kedua edisi:

| Kendala | 2022 | 2024 |
| --- | --- | --- |
| Permodalan | 36,84% | 36,41% |
| Permintaan dan pemasaran | 35,26% (kurangnya permintaan) | 20,52% (kesulitan memasarkan produk) |
| Tenaga kerja terampil | 9,98% | 16,03% (kekurangan tenaga kerja terampil digital) |

![Kendala usaha e-commerce](charts/kendala_usaha_2022_2024.png)

Tiga hal penting dari tabel ini. Pertama, kendala terbesar UMKM adalah modal, di kedua tahun, dengan angka yang hampir tidak bergerak. Kedua, masalah berikutnya adalah pasar itu sendiri: kurangnya permintaan dan kesulitan memasarkan produk. Ketiga, dan ini yang paling menentukan untuk menilai rencana pemerintah, biaya atau komisi platform tidak muncul sebagai kendala utama di kedua edisi survei. Pemerintah mendiagnosis penyakit yang tidak dilaporkan pasiennya.

Catatan metodologis yang jujur: rumusan kategori kendala berbeda antar edisi, sehingga tema pada tabel di atas diselaraskan oleh penulis. Angka 2022 untuk tema kedua adalah "kurangnya permintaan barang dan jasa" dan angka 2024 adalah "kesulitan memasarkan produk". Keduanya adalah masalah sisi permintaan dan pemasaran, bukan masalah biaya platform.

## 3. Perilaku penjual dan aliran transaksi bukan di marketplace

Diagnosis yang keliru itu terlihat lebih jelas dari perilaku pelaku usaha sendiri. Dari seluruh usaha e-commerce yang disurvei BPS, kanal yang dipakai untuk berjualan adalah:

| Kanal penjualan | 2022 | 2024 |
| --- | --- | --- |
| Aplikasi pesan instan | 95,17% | 94,76% |
| Media sosial | 41,30% | 29,66% |
| Marketplace | 19,75% | 17,23% |
| Website | 2,09% | 1,36% |

![Kanal penjualan](charts/kanal_penjualan_2022_2024.png)

Hanya sekitar satu dari enam usaha e-commerce yang memakai marketplace, dan pangsanya justru turun dari 2022 ke 2024. Sisanya berjualan lewat WhatsApp dan media sosial, kanal yang gratis, akrab, dan tidak menuntut keterampilan katalog yang rumit. BPS sendiri menulis rendahnya pemanfaatan marketplace ini sebagai pekerjaan rumah bagi pemerintah.

Aliran uangnya mengikuti perilaku yang sama. Total nilai transaksi e-commerce Indonesia pada 2024 mencapai Rp1.288,93 triliun, tetapi pangsa marketplace hanya 15,79 persen atau Rp203,58 triliun. Sebanyak 84,21 persen nilai transaksi mengalir lewat kanal non-marketplace.

![Pangsa nilai transaksi per kanal](charts/pangsa_transaksi_kanal_2024.png)

Sementara itu jumlah usaha e-commerce terus tumbuh, dari 2,36 juta unit pada 2020 menjadi 4,40 juta unit pada 2024, dan 97,38 persen di antaranya adalah usaha mikro dan kecil. Artinya UMKM tidak anti digital. Mereka sudah digital, hanya saja tidak lewat marketplace. Adapun usaha yang belum berjualan online, alasan mereka pada 2022 adalah lebih nyaman berjualan langsung (78,12 persen), tidak tertarik berjualan online (29,94 persen), dan kurang pengetahuan atau keahlian (27,83 persen). Tidak ada satu pun alasan utama yang berbunyi "menunggu marketplace milik negara".

![Pertumbuhan usaha e-commerce](charts/pertumbuhan_usaha_ecommerce.png)

![Alasan tidak berjualan online](charts/alasan_tidak_online_2022.png)

Satu temuan BPS lain layak dicatat. Pada 2022, sebanyak 99,42 persen usaha bertenaga kerja satu sampai empat orang yang berjualan lewat marketplace memperoleh pendapatan dari kanal itu di bawah Rp300 juta per tahun. Marketplace, bagi usaha paling kecil, adalah kanal tambahan yang tipis, bukan mesin pertumbuhan utama.

## 4. Ujian fondasi: rekam jejak PaDi UMKM

Pemerintah tidak membangun dari nol. Fondasi Marketplace Merah Putih adalah PaDi UMKM, platform yang dikembangkan Kementerian BUMN bersama Telkom sejak Agustus 2020. Menilai rencana ini berarti menilai rekam jejak fondasinya.

PaDi UMKM adalah platform pengadaan business to business. Pembelinya adalah BUMN dan grup usahanya yang membeli kebutuhan kantor dan proyek dari UMKM penjual, didorong kewajiban alokasi belanja BUMN untuk UMKM. Ini pasar yang diciptakan oleh regulasi, bukan pasar konsumen yang tumbuh karena pilihan pembeli. Mengubahnya menjadi marketplace konsumen adalah perubahan jenis bisnis, bukan sekadar perluasan fitur.

Skalanya pun perlu dibaca dengan jernih. Nilai transaksi kumulatif yang dipublikasikan Telkom berkembang sebagai berikut: Rp5,1 triliun per Januari 2023, Rp7,5 triliun per pertengahan 2023, Rp13,5 triliun per Juli 2024, dan melampaui Rp27 triliun per akhir 2026, dengan lebih dari 180 ribu penjual dan 115 ribu pembeli tergabung. Pertumbuhannya nyata, tetapi sebagai pembanding, nilai transaksi e-commerce Indonesia dalam satu tahun 2024 saja adalah Rp1.288,93 triliun. Seluruh GMV kumulatif PaDi selama lebih dari enam tahun setara sekitar 2,1 persen dari satu tahun transaksi e-commerce nasional.

![GMV kumulatif PaDi UMKM](charts/padi_gmv_kumulatif.png)

Jumlah UMKM terdaftar di PaDi juga berhenti di kisaran 100 ribu pada 2023 dan 2024, lalu disebut 180 ribu penjual pada akhir 2026. Dibandingkan 4,40 juta usaha e-commerce yang dicatat BPS, jangkauan fondasi ini masih sekitar empat persen. Fondasi yang kecil dan berkarakter pengadaan ini yang diminta melompat menjadi pesaing marketplace konsumen terbesar di Asia Tenggara.

## 5. Tembok efek jaringan: struktur GMV

Lawannya bukan platform kosong. Estimasi Momentum Works atas pangsa GMV platform e-commerce Indonesia menunjukkan konsentrasi yang ekstrem:

| Platform | 2024 | 2025 |
| --- | --- | --- |
| Shopee | 46% | 54% |
| Tokopedia | 23% | (gabungan di bawah) |
| TikTok Shop | 11% | (gabungan di bawah) |
| Tokopedia dan TikTok Shop gabungan | 34% | 38% |
| Bukalapak | 10% | tidak masuk peringkat |
| Lazada | 7% | 6% |
| Blibli | 4% | 3% |

![Pangsa GMV marketplace](charts/pangsa_gmv_2024.png)

Tiga pemain teratas menguasai 80 persen GMV pada 2024. Pada 2025 konsentrasi justru naik: dua kelompok teratas, Shopee dan gabungan Tokopedia dengan TikTok Shop, menguasai 92 persen. Total GMV platform Indonesia versi Momentum Works adalah 56,5 miliar dolar AS pada 2024 dan 57,7 miliar dolar AS pada 2025.

Ini adalah persoalan efek jaringan yang klasik. Pembeli datang karena penjual lengkap, penjual datang karena pembeli ramai. Biaya layanan yang lebih murah tidak menciptakan keramaian. Bukalapak, pemain lokal dengan modal besar dan merek kuat, tersingkir dari peringkat pada 2025. Pertanyaan yang harus dijawab rencana Marketplace Merah Putih bukan "berapa biaya layanannya", melainkan "dari mana datangnya puluhan juta pembeli pertama".

Angka pangsa GMV di atas adalah estimasi pihak ketiga, bukan statistik resmi, dan diperlakukan sebagai estimasi di seluruh project ini. Sebagai pembanding definisi, e-Conomy SEA 2025 menaksir e-commerce Indonesia sebesar 71 miliar dolar AS pada 2025 karena cakupannya lebih luas, termasuk video commerce.

## 6. Masalah modal yang terukur: KUR dan kredit UMKM

Kendala modal yang dilaporkan BPS bukan keluhan tanpa bukti. Ia terlihat pada data pembiayaan, dan di situlah negara sebenarnya sudah punya pekerjaan besar yang belum selesai.

Program Kredit Usaha Rakyat menyalurkan dana besar. Pada 2023, realisasi KUR adalah Rp255,8 triliun atau 86,1 persen dari target Rp297 triliun, kepada 4,57 juta debitur. Pada 2024, realisasi mencapai Rp280,28 triliun per 23 Desember, melampaui target Rp280 triliun, dan angka final yang dikutip di DPR adalah Rp282,4 triliun kepada 4,94 juta debitur. Target 2025 ditetapkan Rp300 triliun.

![KUR target dan realisasi](charts/kur_target_realisasi.png)

Namun skala itu perlu dibandingkan dengan kebutuhan. Debitur KUR 2024 sebanyak 4,94 juta, sementara data tunggal pemerintah mencatat 30,1 juta unit UMKM dan BPS mencatat 4,40 juta usaha yang sudah e-commerce saja. Rata rata penyaluran per debitur KUR 2024 adalah sekitar Rp57 juta. KUR menjangkau sebagian kecil UMKM setiap tahunnya, dan kumulatif sejak 2015 pun baru 47,9 juta debitur sampai Oktober 2024, angka yang di dalamnya termasuk debitur yang berulang.

Di luar KUR, kredit UMKM perbankan menunjukkan tren yang mengkhawatirkan. Outstanding kredit UMKM naik dari Rp1.351,2 triliun pada 2022 menjadi Rp1.460,2 triliun pada 2023 dan Rp1.478,6 triliun pada September 2024, tetapi pertumbuhannya melambat dari 10,5 persen menjadi 8,06 persen lalu 4,54 persen. Pangsa kredit UMKM terhadap total kredit perbankan turun berturut turut: 20,55 persen pada Desember 2023, 19,24 persen pada Desember 2024, dan 17,49 persen pada Desember 2025, dengan kredit UMKM terkontraksi 0,3 persen sepanjang 2025. Pada saat yang sama NPL kredit UMKM naik dari 3,41 persen pada 2022 menjadi 4,05 persen pada September 2024.

![Kredit UMKM](charts/kredit_umkm_pangsa_npl.png)

Gambaran ini konsisten dengan survei BPS: modal adalah kendala nomor satu, aksesnya menyempit, dan risikonya naik. Setiap rupiah dan perhatian kebijakan yang dialihkan untuk membangun marketplace baru adalah rupiah dan perhatian yang tidak dipakai untuk memperlebar akses modal ini.

## 7. Pasar tradisional: masalah sebenarnya yang tidak dijawab rencana ini

Rencana Marketplace Merah Putih sama sekali tidak menyentuh kanal dagang tertua dan terbesar bagi rakyat kecil: pasar tradisional. Padahal di sanalah jutaan pedagang dan pembeli harian bertemu.

BPS, lewat Profil Pasar Tradisional, Pusat Perbelanjaan, dan Toko Modern Tahun 2018, menghitung 14.182 pasar tradisional atau 88,52 persen dari seluruh sarana perdagangan yang diprofilkan, dengan 2.541.222 pedagang. Pusat perbelanjaan hanya 708 unit dan toko modern 1.131 unit. Pasar tradisional adalah tulang punggung distribusi pangan dan kebutuhan harian Indonesia.

Negara sudah punya program untuk pasar ini, dan program itu belum selesai. Program Pembangunan dan Revitalisasi 5.000 Pasar Rakyat merealisasikan 1.023 unit pada 2015, 793 unit pada 2016, 851 unit pada 2017, 1.545 unit pada 2018, dan 1.037 unit pada 2019, total 5.249 unit. Secara kumulatif sampai 2020, Kemendag menyebut 5.491 pasar dibangun atau direvitalisasi dari total 16.175 pasar rakyat di seluruh Indonesia. Artinya sekitar dua pertiga pasar rakyat belum tersentuh program. Pada 2024, hanya 22 pasar yang dibangun atau direvitalisasi.

![Revitalisasi pasar rakyat](charts/revitalisasi_pasar_2015_2019.png)

Masalah pasar tradisional bersifat fisik dan manajerial: bangunan yang lapuk, drainase dan kebersihan, ketiadaan tempat parkir dan bongkar muat yang layak, rantai pasok yang panjang sehingga harga kalah dari ritel modern, dan pengelolaan yang lemah. Pedagang pasar juga menghadapi kendala modal yang sama dengan UMKM pada umumnya. Tidak satu pun dari masalah itu dijawab oleh sebuah marketplace. Pedagang yang kiosnya bocor dan pembelinya beralih ke minimarket tidak membutuhkan aplikasi lokapasar baru; ia membutuhkan pasarnya diperbaiki dan modal kerjanya diperkuat.

## 8. Penutup konstruktif: apa yang menurut data lebih dibutuhkan

Kritik ini bukan argumen agar negara absen. Data justru menunjukkan di mana kehadiran negara paling dibutuhkan:

1. **Modal dulu, bukan platform.** Kendala nomor satu di dua edisi survei BPS adalah permodalan, pangsa kredit UMKM sedang menyusut, dan NPL naik. Memperlebar KUR dan kredit UMKM yang sehat, termasuk pendampingan agar debitur naik kelas, menjawab kendala yang benar benar dilaporkan pelaku usaha.
2. **Pemasaran dan keterampilan digital.** Seperlima usaha kesulitan memasarkan produk dan 16,03 persen kekurangan tenaga kerja terampil digital. Pelatihan yang melekat pada kanal yang sudah dipakai UMKM, yaitu pesan instan dan media sosial, akan menjangkau mereka di tempat mereka benar benar berjualan, bukan memaksa mereka pindah ke platform baru.
3. **Selesaikan revitalisasi pasar tradisional.** Dua pertiga dari 16.175 pasar rakyat belum tersentuh. Menyelesaikan pekerjaan fisik dan manajerial ini berdampak langsung pada 2,5 juta lebih pedagang dan pada harga pangan harian rakyat.
4. **Kalau tetap membangun platform, uji dengan angka yang benar.** Keberhasilan Marketplace Merah Putih jangan diukur dari jumlah UMKM terdaftar, melainkan dari pangsa nilai transaksi dan pendapatan penjualnya, dibandingkan dengan biaya membangun dan mengoperasikannya. Rekam jejak PaDi menunjukkan pendaftaran mudah diumumkan; transaksi yang berarti jauh lebih sulit.
5. **Perkuat yang sudah berjalan.** PaDi UMKM bernilai untuk pengadaan B2B, dan di sana ia memang bekerja. Memperdalam peran itu, misalnya memperluas pembeli non BUMN dan mempercepat pembayaran kepada UMKM, lebih realistis daripada mengubahnya menjadi penantang Shopee.

Kemajuan UMKM dan pasar tradisional tidak diukur dari bertambahnya satu logo platform baru, melainkan dari berkurangnya kendala yang mereka laporkan sendiri: modal yang terjangkau, produk yang laku, keterampilan yang naik, dan pasar tempat mereka berjualan yang layak.

## 9. Sumber dan batasan

### Sumber

- BPS, Statistik eCommerce 2022/2023 dan Statistik E-Commerce 2024: kendala usaha, kanal penjualan, jumlah dan sebaran usaha, alasan tidak berjualan online, nilai transaksi per kanal, dan distribusi pendapatan per kanal.
- BPS, Profil Pasar Tradisional, Pusat Perbelanjaan, dan Toko Modern Tahun 2018, serta Direktori Pasar Tradisional dan Pusat Perbelanjaan 2017: jumlah pasar dan pedagang.
- PT Telkom Indonesia dan Kementerian BUMN, pernyataan terpublikasi 2023 sampai 2026: rekam jejak PaDi UMKM. Rincian per angka ada di `data_raw/CATATAN_SUMBER_TAMBAHAN.md`.
- Momentum Works, Ecommerce in Southeast Asia edisi 2024, 2025, dan 2026: pangsa GMV platform (estimasi pihak ketiga). Pembanding definisi dari e-Conomy SEA 2025 (Google, Temasek, Bain).
- Kemenko Perekonomian: target dan realisasi KUR 2023 sampai 2025 serta kumulatif sejak 2015.
- Bank Indonesia, dikutip Kontan, Jakarta365, Suar.id, dan Validnews: outstanding, pertumbuhan, NPL, dan pangsa kredit UMKM.
- Kementerian Perdagangan, termasuk Direktorat Jenderal Perdagangan Dalam Negeri dan pernyataan Wakil Menteri Perdagangan 2021 serta Menteri Perdagangan 2025: realisasi revitalisasi pasar rakyat.
- Catatan penggalian BPS, termasuk status unduhan PDF yang gagal dari jaringan project ini, didokumentasikan di `data_raw/bps/CATATAN_SUMBER.md`.

### Batasan, dinyatakan apa adanya

1. Angka BPS 2024 dalam project ini diverifikasi dari ringkasan resmi BPS dan kutipan media serta jurnal atas publikasinya, belum dari PDF publikasi halaman per halaman, karena server BPS tidak dapat dijangkau dari jaringan lingkungan pembangunan project ini. Angka 2022 dikutip langsung dari teks lengkap publikasi.
2. Kategori kendala BPS berubah rumusan antar edisi survei. Perbandingan 2022 dan 2024 pada tema permintaan dan pemasaran serta tenaga kerja terampil adalah penyelarasan penulis dan dinyatakan terbuka di grafik dan notebook.
3. Data pasar tradisional BPS yang dipakai adalah Profil 2018 dan Direktori 2017, dengan direktori terakhir BPS terbit 2020. Ini data yang relatif tua untuk argumen 2026, dan tidak ada seri yang lebih baru yang dapat dijangkau project ini.
4. Pangsa GMV marketplace adalah estimasi Momentum Works, bukan statistik resmi. Pangsa 2024 berjumlah 101 persen karena pembulatan di sumbernya.
5. Angka PaDi UMKM adalah klaim yang dipublikasikan Telkom pada tanggal tanggal tertentu, bukan seri tahunan yang diaudit, dan antar pernyataan terdapat perbedaan kecil untuk tahun yang sama (dicatat di berkas sumber tambahan).
6. Terdapat perbedaan angka revitalisasi antar sumber resmi: Kemendag dikutip pada 2026 menyebut 5.075 pasar direvitalisasi sepanjang 2015 sampai 2024, lebih kecil dari klaim kumulatif 5.491 unit sampai 2020. Project ini memakai seri tahunan Direktorat Jenderal Perdagangan Dalam Negeri dan menyatakan perbedaan ini apa adanya.
7. Irisan harga bahan pokok PIHPS tidak dimasukkan. Situs hargapangan.id mengembalikan HTTP 521 pada percobaan berulang dari jaringan project ini pada 3 Desember 2026, dan jalur lama di situs Bank Indonesia mengembalikan 404. Ketiadaan data harga ini membatasi bagian pasar tradisional pada sisi jumlah dan revitalisasi pasar.
8. Realisasi KUR 2025 setahun penuh belum dipublikasikan pada saat penggalian, sehingga grafik KUR hanya menampilkan target untuk 2025.

## Isi project dan cara menjalankan

- `data_clean/`: tiga belas berkas CSV, delapan dari BPS dan lima dari jalur pelengkap (PaDi UMKM, pangsa GMV, KUR, kredit UMKM, revitalisasi pasar).
- `data_raw/bps/CATATAN_SUMBER.md` dan `data_raw/CATATAN_SUMBER_TAMBAHAN.md`: dokumentasi sumber per angka.
- `analysis.py`: memuat semua CSV dan menggambar sepuluh grafik ke `charts/`. Jalankan dengan `python3 analysis.py`.
- `notebook.ipynb`: versi notebook dari analisis yang sama, sudah dieksekusi ujung ke ujung. Dibangun oleh `make_notebook.py` dan dijalankan oleh `run_notebook.py`.
- `powerbi/`: dashboard Power BI dalam format PBIP (model TMDL dan report PBIR), dibangun oleh `build_powerbi.py`. Cara membuka dan catatan statusnya ada di `powerbi/README.md`.
- `charts/`: sepuluh grafik PNG yang dirujuk tulisan ini.
