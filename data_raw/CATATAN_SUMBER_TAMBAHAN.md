# Catatan Sumber Tambahan: Empat Jalur Pelengkap (digali 3 Desember 2026)

Dokumen ini mencatat sumber setiap angka pelengkap di luar BPS. Semua angka adalah klaim yang dipublikasikan penerbitnya, bukan hasil ukur project ini. Perbedaan angka antar sumber dinyatakan apa adanya.

## 1. Rekam jejak PaDi UMKM (data_clean/padi_umkm_rekam_jejak.csv)

Sifat platform: PaDi UMKM (Pasar Digital UMKM) adalah platform pengadaan business to business (B2B) yang dikembangkan Kementerian BUMN bersama PT Telkom Indonesia, diluncurkan Agustus 2020. Pembelinya adalah BUMN dan grup usahanya yang membeli kebutuhan pengadaan dari UMKM penjual. Platform ini bukan marketplace konsumen.

Angka per angka:

- GMV tahunan 2020 Rp171 miliar, 2021 Rp1,5 triliun, 2022 Rp3,7 triliun, dan kumulatif sampai pertengahan 2023 Rp7,3 triliun dari 319 ribu transaksi. Penerbit: PT Telkom Indonesia, pernyataan Direktur Digital Business Muhamad Fajrin Rasyid pada business matching di Surabaya, Juni 2023. Dikutip Majalah ICT: https://www.majalahict.com/komitmen-telkom-akselerasi-peningkatan-ekonomi-digital-indonesia-melalui-padi-umkm/
- Kumulatif per Januari 2023: nilai transaksi lebih dari Rp5,1 triliun dari 240 ribu transaksi, 92 BUMN tergabung, lebih dari 55 ribu UMKM terdaftar. Penerbit: PT Telkom Indonesia, siaran pers business matching 19 Januari 2023. Dikutip Dinas Komunikasi dan Informatika Provinsi Jawa Timur: https://kominfo.jatimprov.go.id/index.php/berita/pelaku-umkm-capai-transaksi-lebih-dari-rp30-miliar
- Kumulatif per pertengahan 2023: nilai transaksi Rp7,5 triliun dari lebih 340 ribu transaksi di 100 ribu UMKM. Penerbit: PT Telkom Indonesia, media gathering 3 Agustus 2023. Dikutip IndoTelko: https://www.indotelko.com/read/1691104844/padi-umkm-perluas-pasar-umkm-ke-bumn-dan-luar-bumn
- Kumulatif per Juli 2024: nilai transaksi Rp13,5 triliun, lebih dari 750 ribu transaksi, lebih dari 100.000 UMKM terverifikasi, lebih dari 32.000 pembeli aktif dari lingkungan BUMN. Dikutip repositori Universitas Negeri Jakarta: http://repository.unj.ac.id/id/document/880751
- Kumulatif per akhir 2026: lebih dari 180 ribu penjual dan 115 ribu pembeli, GMV melampaui Rp27 triliun. Konteksnya adalah rencana Danantara mengembangkan penerus PaDi (disebut Padisera dalam artikel ini) dari B2B pengadaan ke konsumen ritel. Dikutip KabarBursa, November 2026: https://www.kabarbursa.com/makro/danantara-siapkan-padisera-ambisi-perluas-pasar-umkm-dari-pengadaan-bumn-ke-konsumen-ritel

Catatan perbedaan: untuk tahun yang sama, angka antar pernyataan Telkom tidak selalu sama. Contohnya nilai 2021 disebut Rp1,5 triliun dalam seri GMV Majalah ICT dan Rp1,8 triliun dalam artikel IndoTelko, dan kumulatif pertengahan 2023 disebut Rp7,3 triliun (Majalah ICT) dan Rp7,5 triliun (IndoTelko). CSV memakai seri GMV Majalah ICT untuk angka tahunan dan mencatat klaim kumulatif apa adanya dengan tanggalnya masing masing.

## 2. Struktur pasar marketplace (data_clean/pangsa_gmv_marketplace.csv)

Penerbit: Momentum Works, laporan Ecommerce in Southeast Asia edisi 2024, 2025, dan 2026. Semua angka adalah ESTIMASI pihak ketiga atas pangsa GMV platform di Indonesia, bukan statistik resmi.

- 2023: Shopee 40 persen, Tokopedia 30 persen, Bukalapak 11 persen.
- 2024: Shopee 46 persen, Tokopedia 23 persen, TikTok Shop 11 persen, Bukalapak 10 persen, Lazada 7 persen, Blibli 4 persen. Jumlahnya 101 persen karena pembulatan di sumbernya.
- 2025: Shopee 54 persen, Tokopedia dan TikTok Shop gabungan 38 persen, Lazada 6 persen, Blibli 3 persen.
- Total GMV platform Indonesia versi Momentum Works: 56,5 miliar dolar AS pada 2024 dan 57,7 miliar dolar AS pada 2025 (naik 2,2 persen).
- Sebagai pembanding definisi yang lebih luas, e-Conomy SEA 2025 (Google, Temasek, dan Bain) menaksir e-commerce Indonesia 71 miliar dolar AS pada 2025 karena memasukkan video commerce. Perbedaan definisi ini nyata dan dicatat agar tidak dicampur.
- Ringkasan liputan: https://newsroom.seaprwire.com/press-releases/finance/indonesias-e-commerce-grew-2-2-last-year-or-14-both-numbers-are-published/ dan https://www.seotal.com/indonesia/digital-marketing-statistics

## 3. Akses modal (data_clean/kur_target_realisasi.csv dan data_clean/kredit_umkm_perbankan.csv)

KUR:

- 2023: target Rp297 triliun, realisasi Rp255,8 triliun (86,1 persen) kepada 4,57 juta debitur, NPL 2,03 persen. Penerbit: Kemenko Perekonomian, siaran pers HM.4.6/529/SET.M.EKON.3/12/2023, 29 Desember 2023: https://www.ekon.go.id/unduh/publikasi/5575/dorong-pemanfaatan-program-pemberdayaan-umkm-pemerintah-lanjutkan-penyaluran-kur-tahun-2024
- 2024: target Rp280 triliun, realisasi Rp280,28 triliun per 23 Desember 2024 (100,1 persen). Penerbit: Kemenko Perekonomian, dirangkum GoodStats: https://goodstats.id/article/data-jumlah-kur-yang-telah-tersalurkan-selama-2024-VPMRZ . Angka final yang dikutip Menteri UMKM dalam rapat Komisi VII DPR, 20 Maret 2025, adalah Rp282,4 triliun kepada 4,94 juta debitur: https://emedia.dpr.go.id/news/2025/03/20/komisi-vii-dorong-pemerataan-akses-kur-bagi-umkm
- 2025: target Rp300 triliun (Kemenko Perekonomian). Realisasi setahun penuh belum dipublikasikan pada saat penggalian.
- Kumulatif KUR 2015 sampai 31 Oktober 2024: Rp1.827,2 triliun kepada 47,9 juta debitur. Penerbit: Kemenko Perekonomian: https://www.ekon.go.id/unduh/publikasi/6059/menuju-satu-dekade-memberi-manfaat-pemerintah-terus-dorong-kur-untuk-usaha-produktif-makmur

Kredit UMKM perbankan:

- Outstanding kredit UMKM: 2022 Rp1.351,2 triliun (tumbuh 10,5 persen, NPL 3,41 persen), 2023 Rp1.460,2 triliun (tumbuh 8,06 persen, NPL 3,71 persen), September 2024 Rp1.478,6 triliun (tumbuh 4,54 persen, NPL 4,05 persen). Penerbit: Bank Indonesia, tabel perkembangan NPL kredit UMKM yang dikutip Kontan, 7 November 2024: https://idx.co.id/StaticData/NewsAndAnnouncement/ANNOUNCEMENTSTOCK/From_EREP/202411/9c214e7e4c_3354888f4a.pdf
- Pangsa kredit UMKM terhadap total kredit perbankan: Desember 2023 20,55 persen, Desember 2024 19,24 persen, Desember 2025 17,49 persen, dan kredit UMKM sepanjang 2025 terkontraksi 0,3 persen yoy. Penerbit: Bank Indonesia, dikutip Jakarta365: https://jakarta365.net/ekonomi/2890116/likuiditas-longgar-bi-prediksi-kredit-2026-tumbuh-8-hingga-12-persen dan Suar.id: https://www.suar.id/insight/menjaga-bisnis-umkm-tetap-berputar/
- Pangsa September 2024 sebesar 19,74 persen menurut paparan OJK, dikutip Validnews: https://validnews.id/ekonomi/ojk-ungkap-alasan-kredit-umkm-makin-tertekan

## 4. Pasar tradisional (data_clean/revitalisasi_pasar_rakyat.csv)

- Program Pembangunan dan Revitalisasi 5.000 Pasar Rakyat, target 5.000 unit untuk 2015 sampai 2019. Realisasi per tahun menurut Direktorat Jenderal Perdagangan Dalam Negeri Kemendag: 2015 sebanyak 1.023 unit, 2016 sebanyak 793 unit, 2017 sebanyak 851 unit, 2018 sebanyak 1.545 unit, 2019 sebanyak 1.037 unit, total 5.249 unit. Dikutip repositori UIN Fatmawati Sukarno Bengkulu: https://repository.uinfasbengkulu.ac.id/id/document/86167 . Angka realisasi 2015 versi Kementerian Sekretariat Negara adalah 1.002 unit dari target 1.017 unit: https://www.setneg.go.id/baca/index/target_revitalisasi_pasar_2015_tercapai
- Kumulatif 2015 sampai 2020: 5.491 pasar rakyat dibangun atau direvitalisasi dari total 16.175 pasar rakyat di seluruh Indonesia. Penerbit: Wakil Menteri Perdagangan Jerry Sambuaga, 8 Desember 2021, dikutip KanalSatu: https://www.kanalsatu.com/id/post/57045/wamendag--revitalisasi-pasar-rakyat-perkuat-pemulihan-ekonomi-nasional-?v=m
- Tahun 2024: 22 pasar dibangun atau direvitalisasi (19 selesai, 3 ditargetkan selesai minggu kedua Januari 2025). Penerbit: Menteri Perdagangan Budi Santoso, konferensi pers capaian kinerja 2024, 6 Januari 2025, dikutip Scribd dokumen capaian Kemendag: https://id.scribd.com/document/828906318/cDjd5oyY0Mel8RWtRxvuerdfwEGIEaar5T5JBkX1
- Catatan perbedaan: artikel yang mengutip Kemendag pada 2026 menyebut 5.075 pasar direvitalisasi sepanjang 2015 sampai 2024 (https://afu.id/ekonomi/ekonom-daya-beli-melemah-pemerintah-harus-percepat-revitalisasi-pasar-tradisional), lebih kecil daripada klaim kumulatif 5.491 unit sampai 2020. Perbedaan ini kemungkinan berasal dari perbedaan cakupan hitung (dibangun baru versus direvitalisasi) dan tidak dapat didamaikan dari sumber terbuka. Project ini memakai seri tahunan Ditjen Perdagangan Dalam Negeri dan klaim Wamendag 2021, dan menyatakan perbedaan ini di README.

## 5. PIHPS: tidak terjangkau dari VM ini

Pusat Informasi Harga Pangan Strategis (PIHPS) Nasional Bank Indonesia di hargapangan.id dicoba pada 3 Desember 2026. Hasilnya: halaman utama dan halaman tabel harga mengembalikan HTTP 521 (server tidak dapat dijangkau dari jaringan VM ini) pada percobaan berulang, dan jalur lama di www.bi.go.id/hargapangan mengembalikan 404. Irisan harga bahan pokok PIHPS karena itu TIDAK dimasukkan ke project ini. Ketiadaannya dinyatakan terbuka di README, bukan ditambal dengan angka dari sumber yang tidak jelas.
