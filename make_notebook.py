"""Membangun notebook.ipynb yang mencerminkan analysis.py.

Sel kode memuat data dari data_clean/, menghitung angka kunci secara langsung,
dan memanggil fungsi grafik dari analysis.py agar hasilnya identik.
Jalankan: python3 make_notebook.py lalu python3 run_notebook.py
"""

import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3"},
}

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s))
code = lambda s: cells.append(nbf.v4.new_code_cell(s))

md(
    "# Marketplace Merah Putih: Menguji Diagnosis Pemerintah dengan Data\n"
    "\n"
    "Pada 2 Desember 2026 Menteri UMKM mengumumkan rencana menghadirkan Marketplace Merah Putih, "
    "dengan alasan biaya operasional, pemasaran, dan administrasi platform yang tinggi memberatkan UMKM. "
    "Notebook ini menguji diagnosis tersebut dengan data BPS dan empat jalur data pelengkap: rekam jejak PaDi UMKM, "
    "struktur GMV marketplace, realisasi KUR dan kredit UMKM, serta kondisi pasar tradisional.\n"
    "\n"
    "Semua angka dibaca dari berkas CSV di folder `data_clean/`. Grafik ditulis ke folder `charts/` "
    "oleh fungsi di `analysis.py`, sehingga notebook dan skrip menghasilkan keluaran yang sama."
)
code(
    "import os\n"
    "import pandas as pd\n"
    "\n"
    "import analysis as A\n"
    "\n"
    "pd.set_option('display.width', 120)\n"
    "kendala = A.load('kendala_usaha_ecommerce.csv')\n"
    "media = A.load('media_penjualan_usaha_ecommerce.csv')\n"
    "usaha = A.load('jumlah_usaha_ecommerce.csv')\n"
    "transaksi = A.load('nilai_transaksi_per_kanal_2024.csv')\n"
    "alasan = A.load('alasan_tidak_berjualan_online.csv')\n"
    "padi = A.load('padi_umkm_rekam_jejak.csv')\n"
    "gmv = A.load('pangsa_gmv_marketplace.csv')\n"
    "kur = A.load('kur_target_realisasi.csv')\n"
    "kredit = A.load('kredit_umkm_perbankan.csv')\n"
    "revitalisasi = A.load('revitalisasi_pasar_rakyat.csv')\n"
    "pasar_bps = A.load('pasar_tradisional_bps.csv')\n"
    "print('Semua berkas data_clean terbaca.')\n"
)

md(
    "## 1. Diagnosis BPS: kendala terbesar adalah modal\n"
    "\n"
    "Survei eCommerce BPS menanyakan kendala utama yang dihadapi usaha. Pada 2022 dan 2024 jawabannya konsisten: "
    "permodalan selalu terbesar. Biaya atau komisi platform tidak muncul sebagai kendala utama pada kedua edisi."
)
code(
    "print(kendala.pivot_table(index='kendala', columns='tahun_data', values='persen'))\n"
    "A.chart_kendala()\n"
)
md("![Kendala usaha](charts/kendala_usaha_2022_2024.png)")

md(
    "## 2. Perilaku penjual: kanal utama adalah pesan instan\n"
    "\n"
    "Hanya sebagian kecil usaha e-commerce yang memakai marketplace. Kanal yang benar benar dipakai adalah "
    "aplikasi pesan instan dan media sosial, dan pola ini stabil dari 2022 ke 2024."
)
code(
    "print(media.pivot_table(index='media_penjualan', columns='tahun_data', values='persen'))\n"
    "A.chart_kanal()\n"
)
md("![Kanal penjualan](charts/kanal_penjualan_2022_2024.png)")

md(
    "Nilai transaksi mengikuti perilaku yang sama. Dari total nilai transaksi e-commerce 2024 sebesar "
    "Rp1.288,93 triliun, pangsa marketplace hanya 15,79 persen."
)
code(
    "print(transaksi[['kanal', 'persen_dari_nilai_transaksi', 'nilai_rp_triliun']])\n"
    "A.chart_transaksi()\n"
)
md("![Pangsa transaksi](charts/pangsa_transaksi_kanal_2024.png)")

md(
    "## 3. Usaha e-commerce terus tumbuh, dan yang belum online punya alasan lain\n"
    "\n"
    "Jumlah usaha e-commerce naik dari 2,36 juta pada 2020 menjadi 4,40 juta pada 2024, dan 97,38 persen di antaranya "
    "usaha mikro dan kecil. Usaha yang belum berjualan online menyebut kenyamanan berjualan langsung dan kurangnya "
    "pengetahuan atau keahlian, bukan ketiadaan platform."
)
code(
    "print(usaha[['tahun_data', 'jumlah_usaha', 'pertumbuhan_persen']])\n"
    "A.chart_usaha()\n"
    "print(alasan[['alasan', 'persen']])\n"
    "A.chart_alasan()\n"
)
md(
    "![Pertumbuhan usaha](charts/pertumbuhan_usaha_ecommerce.png)\n"
    "\n"
    "![Alasan tidak online](charts/alasan_tidak_online_2022.png)"
)

md(
    "## 4. Ujian fondasi: rekam jejak PaDi UMKM\n"
    "\n"
    "PaDi UMKM adalah platform pengadaan B2B untuk BUMN, bukan marketplace konsumen. Setelah berjalan sejak 2020, "
    "GMV kumulatif yang dipublikasikan Telkom mencapai Rp27 triliun pada akhir 2026. Angka itu setara sekitar "
    "2,1 persen dari nilai transaksi e-commerce nasional dalam satu tahun 2024 saja."
)
code(
    "kum = padi[padi.jenis_angka == 'GMV kumulatif']\n"
    "print(kum[['tanggal_klaim', 'nilai', 'satuan']])\n"
    "terakhir = float(kum.nilai.iloc[-1])\n"
    "total_nasional = float(transaksi.nilai_rp_triliun.sum())\n"
    "print('GMV kumulatif PaDi terakhir: Rp', terakhir, 'triliun')\n"
    "print('Total nilai transaksi e-commerce 2024: Rp', round(total_nasional, 2), 'triliun')\n"
    "print('Rasio PaDi terhadap satu tahun transaksi nasional: ', round(100 * terakhir / total_nasional, 2), 'persen')\n"
    "A.chart_padi()\n"
)
md("![PaDi UMKM](charts/padi_gmv_kumulatif.png)")

md(
    "## 5. Tembok efek jaringan: struktur GMV marketplace\n"
    "\n"
    "Estimasi Momentum Works menunjukkan pasar yang sangat terkonsentrasi. Platform baru, termasuk yang didukung "
    "negara, harus merebut trafik dari tiga pemain teratas yang sudah menguasai 80 persen GMV."
)
code(
    "d24 = gmv[gmv.tahun == 2024].sort_values('pangsa_gmv_persen', ascending=False)\n"
    "print(d24[['platform', 'pangsa_gmv_persen']])\n"
    "print('Dua pemain teratas 2024:', d24.pangsa_gmv_persen.iloc[:2].sum(), 'persen')\n"
    "print('Tiga pemain teratas 2024:', d24.pangsa_gmv_persen.iloc[:3].sum(), 'persen')\n"
    "A.chart_gmv()\n"
)
md("![Pangsa GMV](charts/pangsa_gmv_2024.png)")

md(
    "## 6. Masalah modal yang terukur: KUR dan kredit UMKM\n"
    "\n"
    "Kendala modal yang dilaporkan BPS terlihat pada data pembiayaan. KUR menyalurkan ratusan triliun rupiah, "
    "tetapi debiturnya hanya sebagian kecil dari puluhan juta UMKM. Pada saat yang sama pangsa kredit UMKM "
    "terhadap total kredit perbankan menyusut dan NPL nya naik."
)
code(
    "print(kur[['tahun', 'target_rp_triliun', 'realisasi_rp_triliun', 'persen_dari_target', 'jumlah_debitur_juta']])\n"
    "A.chart_kur()\n"
    "print(kredit[['periode', 'outstanding_rp_triliun', 'npl_persen', 'pangsa_dari_total_kredit_persen']])\n"
    "A.chart_kredit()\n"
)
md(
    "![KUR](charts/kur_target_realisasi.png)\n"
    "\n"
    "![Kredit UMKM](charts/kredit_umkm_pangsa_npl.png)"
)

md(
    "## 7. Pasar tradisional: masalah yang tidak dijawab rencana ini\n"
    "\n"
    "Pasar tradisional adalah kanal dagang utama bagi jutaan pedagang dan pembeli harian. BPS menghitung 14.182 pasar "
    "tradisional dengan 2.541.222 pedagang pada 2018. Program revitalisasi Kemendag membangun atau merevitalisasi "
    "5.249 unit pada 2015 sampai 2019 dan 5.491 unit secara kumulatif sampai 2020, dari total 16.175 pasar rakyat. "
    "Artinya sekitar dua pertiga pasar belum tersentuh, dan persoalannya bersifat fisik serta manajerial: bangunan, "
    "kebersihan, rantai pasok, dan daya saing harga. Tidak satu pun dari persoalan itu dijawab oleh marketplace baru."
)
code(
    "yr = revitalisasi[revitalisasi.realisasi_unit.notna()]\n"
    "print(yr[['tahun', 'realisasi_unit']])\n"
    "print('Total 2015 sampai 2019:', yr[yr.tahun <= 2019].realisasi_unit.sum(), 'unit')\n"
    "print(pasar_bps[pasar_bps.tahun_data == 2018][['uraian', 'jumlah']])\n"
    "A.chart_revitalisasi()\n"
)
md("![Revitalisasi pasar](charts/revitalisasi_pasar_2015_2019.png)")

md(
    "## 8. Kesimpulan\n"
    "\n"
    "Data menunjukkan ketidaksesuaian diagnosis. Pemerintah menyebut biaya platform sebagai masalah dan menawarkan "
    "marketplace baru sebagai obat. BPS menunjukkan masalah yang dilaporkan pelaku usaha adalah modal, permintaan "
    "dan pemasaran, serta keterampilan digital. Perilaku penjual dan aliran uangnya berada di pesan instan dan media "
    "sosial. Fondasi yang ditawarkan, PaDi UMKM, adalah platform pengadaan B2B berskala kecil dibanding pasar. "
    "Di hilir, pasar tradisional menunggu pembenahan fisik dan manajemen yang belum selesai. Kritik lengkap, "
    "termasuk batasan data, ada di README.md project ini."
)

nb.cells = cells
with open("notebook.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("notebook.ipynb ditulis:", len(cells), "sel")
