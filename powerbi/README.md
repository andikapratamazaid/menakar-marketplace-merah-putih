# Dashboard Power BI: MarketplaceMerahPutih (PBIP)

Folder ini berisi versi Power BI Project (PBIP) dari analisis Marketplace Merah Putih: sebuah model semantik TMDL di atas berkas CSV di `../data_clean/` dan definisi report dengan lima halaman yang mengikuti alur telaah di README utama.

## Isi

- `MarketplaceMerahPutih.pbip`: berkas project yang dibuka.
- `MarketplaceMerahPutih.SemanticModel/`: model dalam format TMDL.
  - Sebelas tabel, masing masing dimuat dari satu CSV di `data_clean/`: `bps_kendala`, `bps_media`, `bps_usaha`, `bps_transaksi`, `bps_alasan`, `padi_rekam_jejak`, `gmv_pangsa`, `kur`, `kredit_umkm`, `pasar_revitalisasi`, dan `pasar_tradisional`.
  - Tabel tabel ini adalah agregat terpublikasi, bukan skema bintang, jadi model tidak memakai relationship antar tabel. Setiap visual berdiri di atas tabelnya sendiri.
  - Measure DAX utama: Kendala Permodalan 2024 dan 2022, Pangsa Marketplace Usaha 2024, Pangsa Pesan Instan 2024, Pangsa Nilai Marketplace, Total Nilai Transaksi, Jumlah Usaha 2024, GMV Kumulatif PaDi dan GMV Kumulatif PaDi 2026, Pangsa Shopee 2024, Pangsa Tiga Teratas 2024, Total Target KUR, Total Realisasi KUR, Realisasi KUR 2024, Capaian KUR 2024, dan Total Realisasi Revitalisasi, ditambah measure penjumlahan sederhana untuk kebutuhan visual.
- `MarketplaceMerahPutih.Report/`: report dalam format PBIR dengan lima halaman.
  - **Gambaran Umum**: empat kartu angka kunci (kendala permodalan 36,41 persen, usaha yang memakai marketplace 17,23 persen, pangsa nilai transaksi marketplace 15,79 persen, usaha e-commerce 4.400.000), grafik kanal penjualan, grafik jumlah usaha, dan slicer tahun.
  - **Kendala Usaha**: grafik batang kendala 2022 dan 2024, dua kartu permodalan, dan tabel rincian BPS.
  - **Kanal Penjualan dan Transaksi**: grafik kanal penjualan, donat nilai transaksi per kanal, dan grafik alasan tidak berjualan online.
  - **Fondasi dan Pasar**: grafik pangsa GMV dengan slicer tahun dan dua kartu konsentrasi, grafik target dan realisasi KUR, dan garis GMV kumulatif PaDi UMKM.
  - **Pasar Tradisional**: grafik revitalisasi per tahun, kartu total revitalisasi, tabel profil pasar BPS, dan tabel rincian revitalisasi.

## Cara membuka dan refresh

1. Pasang Power BI Desktop (build pertengahan 2024 atau yang lebih baru dapat membuka project PBIP).
2. Sebelum membuka, atur jalur folder data. Model membaca CSV lewat parameter teks bernama `DataPath`, yang didefinisikan di `MarketplaceMerahPutih.SemanticModel/definition/model.tmdl`. Ubah nilai placeholder di berkas itu menjadi jalur absolut folder `data_clean` project ini di mesin Anda, contohnya `C:\\Users\\anda\\marketplace-merah-putih-critique\\data_clean` (pertahankan garis miring terbalik ganda di dalam berkas TMDL). Nilai ini juga dapat diubah dari dalam Power BI Desktop lewat Transform data, lalu Manage parameters.
3. Buka `MarketplaceMerahPutih.pbip` dan tekan Refresh. Kesebelas tabel dimuat dari CSV; tidak ada sumber data lain.
4. Catatan teknis: partisi M memakai `QuoteStyle.Csv` karena kolom catatan pada beberapa CSV project ini memuat koma di dalam tanda kutip. Jangan menggantinya menjadi QuoteStyle.None, karena kolom akan bergeser saat refresh.
5. Untuk memperbarui dashboard dengan data yang lebih baru, perbarui dulu CSV di `data_clean/`, lalu refresh kembali.

## Catatan status yang jujur

Model dan definisi report di folder ini ditulis sebagai teks (TMDL dan PBIR) dan sudah diperiksa validitas struktural serta keutuhan JSON nya, tetapi belum pernah dirender di Power BI Desktop karena lingkungan pembangunan project ini tidak memiliki instalasi Power BI. Verifikasi visual, termasuk tata letak, format angka, dan refresh pertama terhadap CSV, terjadi saat Anda membuka project ini di Power BI Desktop. Bila Desktop menawarkan peningkatan versi definisi report saat penyimpanan pertama, menerimanya adalah hal yang wajar dan tidak berbahaya.
