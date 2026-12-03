"""Analisis data untuk kritik rencana Marketplace Merah Putih.

Semua angka dibaca dari berkas CSV di data_clean/ (hasil penggalian BPS dan
empat jalur pelengkap). Skrip ini hanya menghitung dan menggambar ulang angka
yang ada di berkas tersebut, tidak menambahkan data dari luar.

Jalankan: python3 analysis.py
Keluaran: berkas PNG di charts/ dan ringkasan angka di terminal.
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
DC = os.path.join(BASE, "data_clean")
CH = os.path.join(BASE, "charts")
os.makedirs(CH, exist_ok=True)

NAVY = "#0F2239"
GOLD = "#F2B01E"
GRAY = "#8a8f98"
LIGHT = "#d7dce2"

plt.rcParams.update(
    {
        "font.size": 10,
        "axes.edgecolor": "#cccccc",
        "axes.linewidth": 0.8,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "figure.dpi": 150,
    }
)


def fmt_id(x, dec=2):
    """Format angka gaya Indonesia: pemisah ribuan titik, desimal koma."""
    s = f"{x:,.{dec}f}"
    return s.replace(",", " ").replace(".", ",").replace(" ", ".")


def load(name):
    return pd.read_csv(os.path.join(DC, name))


def save(fig, name):
    path = os.path.join(CH, name)
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    print("chart:", name)
    return path


def bar_labels(ax, bars, dec=2, suffix="%"):
    for b in bars:
        v = b.get_height()
        if pd.isna(v):
            continue
        ax.annotate(
            fmt_id(v, dec) + suffix,
            (b.get_x() + b.get_width() / 2, v),
            ha="center",
            va="bottom",
            fontsize=9,
        )


# ---------------------------------------------------------------- BPS: kendala
def chart_kendala():
    df = load("kendala_usaha_ecommerce.csv")
    themes = {
        "Permodalan": {2022: "Kurang permodalan", 2024: "Keterbatasan permodalan"},
        "Permintaan dan\npemasaran": {
            2022: "Kurangnya permintaan barang dan jasa",
            2024: "Kesulitan memasarkan produk",
        },
        "Tenaga kerja\nterampil": {
            2022: "Kurang tenaga kerja terampil",
            2024: "Kekurangan tenaga kerja terampil digital",
        },
    }
    rows = []
    for theme, per_year in themes.items():
        row = {"tema": theme}
        for year, label in per_year.items():
            sel = df[(df.tahun_data == year) & (df.kendala == label)]
            row[year] = float(sel.persen.iloc[0]) if len(sel) else None
        rows.append(row)
    t = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(8.2, 4.6))
    x = range(len(t))
    w = 0.38
    b1 = ax.bar([i - w / 2 for i in x], t[2022], w, color=GRAY, label="2022")
    b2 = ax.bar([i + w / 2 for i in x], t[2024], w, color=NAVY, label="2024")
    bar_labels(ax, b1)
    bar_labels(ax, b2)
    ax.set_xticks(list(x))
    ax.set_xticklabels(t.tema)
    ax.set_ylabel("Persen usaha e-commerce")
    ax.set_ylim(0, 44)
    ax.set_title("Kendala terbesar usaha e-commerce: modal, bukan biaya platform")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.03,
        "Rumusan kategori berbeda antar edisi survei, tema diselaraskan penulis. Biaya atau komisi platform\n"
        "tidak muncul sebagai kendala utama pada kedua edisi. Sumber: BPS, Statistik eCommerce 2022/2023 dan Statistik E-Commerce 2024.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "kendala_usaha_2022_2024.png")


# ------------------------------------------------------- BPS: kanal penjualan
def chart_kanal():
    df = load("media_penjualan_usaha_ecommerce.csv")
    df["media"] = df.media_penjualan.str.replace(
        "Marketplace/platform digital", "Marketplace"
    )
    piv = df.pivot_table(index="media", columns="tahun_data", values="persen")
    order = ["Aplikasi pesan instan", "Media sosial", "Marketplace", "Email", "Website"]
    piv = piv.reindex([o for o in order if o in piv.index])
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    y = range(len(piv))
    h = 0.38
    b1 = ax.barh([i + h / 2 for i in y], piv[2022], h, color=GRAY, label="2022")
    b2 = ax.barh([i - h / 2 for i in y], piv[2024], h, color=NAVY, label="2024")
    for bars in (b1, b2):
        for b in bars:
            v = b.get_width()
            if pd.isna(v):
                continue
            ax.annotate(
                fmt_id(v) + "%",
                (v + 1.5, b.get_y() + b.get_height() / 2),
                va="center",
                fontsize=9,
            )
    ax.set_yticks(list(y))
    ax.set_yticklabels(piv.index)
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xlabel("Persen usaha e-commerce yang memakai kanal (jawaban boleh lebih dari satu)")
    ax.set_title("UMKM berjualan lewat pesan instan, bukan marketplace")
    ax.legend(frameon=False, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.02,
        "Sumber: BPS, Statistik eCommerce 2022/2023 dan Statistik E-Commerce 2024.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "kanal_penjualan_2022_2024.png")


# ------------------------------------------------- BPS: nilai transaksi kanal
def chart_transaksi():
    df = load("nilai_transaksi_per_kanal_2024.csv")
    fig, ax = plt.subplots(figsize=(8.2, 3.9))
    labels = ["Marketplace", "Non-marketplace\n(pesan instan, media sosial, website, lain-lain)"]
    vals = [
        float(df[df.kanal == "Marketplace"].persen_dari_nilai_transaksi.iloc[0]),
        float(df[df.kanal.str.startswith("Non-marketplace")].persen_dari_nilai_transaksi.iloc[0]),
    ]
    rp = [
        float(df[df.kanal == "Marketplace"].nilai_rp_triliun.iloc[0]),
        float(df[df.kanal.str.startswith("Non-marketplace")].nilai_rp_triliun.iloc[0]),
    ]
    bars = ax.barh(labels, vals, color=[GOLD, NAVY], height=0.55)
    for b, v, r in zip(bars, vals, rp):
        ax.annotate(
            f"{fmt_id(v)}% (Rp{fmt_id(r, 0)} triliun)",
            (v + 1.5, b.get_y() + b.get_height() / 2),
            va="center",
            fontsize=10,
        )
    ax.set_xlim(0, 108)
    ax.set_xlabel("Pangsa nilai transaksi e-commerce 2024 (total Rp1.288,93 triliun)")
    ax.set_title("Nilai transaksi pun mengalir di luar marketplace")
    ax.invert_yaxis()
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.02,
        "Sumber: BPS, Statistik E-Commerce 2024.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "pangsa_transaksi_kanal_2024.png")


# ------------------------------------------------------ BPS: jumlah usaha
def chart_usaha():
    df = load("jumlah_usaha_ecommerce.csv").sort_values("tahun_data")
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    bars = ax.bar(
        df.tahun_data.astype(str),
        df.jumlah_usaha / 1e6,
        color=NAVY,
        width=0.55,
    )
    for b, v, g in zip(bars, df.jumlah_usaha / 1e6, df.pertumbuhan_persen):
        label = fmt_id(v) + " jt"
        if pd.notna(g):
            label += f"  (+{fmt_id(g, 1)}%)"
        ax.annotate(
            label,
            (b.get_x() + b.get_width() / 2, v + 0.09),
            ha="center",
            fontsize=9.5,
        )
    ax.set_ylim(0, 5.1)
    ax.set_ylabel("Juta usaha")
    ax.set_title("Usaha e-commerce tumbuh terus, 97,38 persen mikro dan kecil (2024)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.02,
        "Sumber: BPS, Statistik eCommerce 2022/2023 dan Statistik E-Commerce 2024. Angka 2020, 2021, 2023, 2024 dibulatkan dari seri publikasi.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "pertumbuhan_usaha_ecommerce.png")


# ------------------------------------------------- BPS: alasan tidak online
def chart_alasan():
    df = load("alasan_tidak_berjualan_online.csv").sort_values("persen")
    fig, ax = plt.subplots(figsize=(8.2, 3.6))
    bars = ax.barh(df.alasan, df.persen, color=NAVY, height=0.5)
    for b, v in zip(bars, df.persen):
        ax.annotate(
            fmt_id(v) + "%",
            (v + 1.5, b.get_y() + b.get_height() / 2),
            va="center",
            fontsize=10,
        )
    ax.set_xlim(0, 92)
    ax.set_xlabel("Persen usaha yang tidak berjualan online (2022)")
    ax.set_title("Yang belum online: nyaman offline dan kurang keahlian, bukan menunggu platform baru")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.02,
        "Sumber: BPS, Statistik eCommerce 2022/2023, Gambar 1.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "alasan_tidak_online_2022.png")


# ------------------------------------------------------------------ PaDi UMKM
def chart_padi():
    df = load("padi_umkm_rekam_jejak.csv")
    kum = df[df.jenis_angka == "GMV kumulatif"].copy()
    kum["urutan"] = range(len(kum))
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.plot(kum.tanggal_klaim, kum.nilai, marker="o", color=NAVY, linewidth=2)
    ax.fill_between(kum.tanggal_klaim, kum.nilai, color=NAVY, alpha=0.08)
    for _, r in kum.iterrows():
        ax.annotate(
            "Rp" + fmt_id(r.nilai, 1) + " T",
            (r.tanggal_klaim, r.nilai),
            textcoords="offset points",
            xytext=(0, 9),
            ha="center",
            fontsize=9.5,
        )
    ax.set_ylim(0, 31)
    ax.set_ylabel("GMV kumulatif yang dipublikasikan (Rp triliun)")
    ax.set_title("Rekam jejak PaDi UMKM: enam tahun, GMV kumulatif Rp27 triliun")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.03,
        "Angka adalah klaim kumulatif yang dipublikasikan Telkom pada tiap tanggal, bukan seri tahunan yang diaudit.\n"
        "Sebagai pembanding, total nilai transaksi e-commerce Indonesia 2024 saja mencapai Rp1.288,93 triliun (BPS).\n"
        "Sumber: pernyataan Telkom 2023 sampai 2026, lihat data_raw/CATATAN_SUMBER_TAMBAHAN.md.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "padi_gmv_kumulatif.png")


# ------------------------------------------------------------------- GMV pasar
def chart_gmv():
    df = load("pangsa_gmv_marketplace.csv")
    d24 = df[df.tahun == 2024].sort_values("pangsa_gmv_persen")
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    bars = ax.barh(d24.platform, d24.pangsa_gmv_persen, color=NAVY, height=0.55)
    bars[-1].set_color(GOLD)
    for b, v in zip(bars, d24.pangsa_gmv_persen):
        ax.annotate(
            fmt_id(v, 0) + "%",
            (v + 1.2, b.get_y() + b.get_height() / 2),
            va="center",
            fontsize=10,
        )
    ax.set_xlim(0, 53)
    ax.set_xlabel("Pangsa GMV platform e-commerce Indonesia, 2024 (persen)")
    ax.set_title("Tembok efek jaringan: Shopee 46 persen, tiga pemain teratas 80 persen")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.03,
        "Estimasi pihak ketiga, bukan statistik resmi. Pada 2025 konsentrasi naik lagi: Shopee 54 persen dan\n"
        "Tokopedia plus TikTok Shop 38 persen. Sumber: Momentum Works, Ecommerce in Southeast Asia 2025 dan 2026.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "pangsa_gmv_2024.png")


# ------------------------------------------------------------------------ KUR
def chart_kur():
    df = load("kur_target_realisasi.csv")
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    x = range(len(df))
    w = 0.38
    b1 = ax.bar([i - w / 2 for i in x], df.target_rp_triliun, w, color=GRAY, label="Target")
    b2 = ax.bar(
        [i + w / 2 for i in x],
        df.realisasi_rp_triliun.fillna(0),
        w,
        color=NAVY,
        label="Realisasi",
    )
    bar_labels(ax, b1, dec=0, suffix=" T")
    for b, v in zip(b2, df.realisasi_rp_triliun):
        if pd.notna(v):
            ax.annotate(
                fmt_id(v, 0) + " T",
                (b.get_x() + b.get_width() / 2, v),
                ha="center",
                va="bottom",
                fontsize=9,
            )
    ax.set_xticks(list(x))
    ax.set_xticklabels(
        [
            "2023\n(86,1% dari target)",
            "2024\n(100,1% dari target)",
            "2025\n(realisasi belum\n dipublikasikan)",
        ]
    )
    ax.set_ylabel("Rp triliun")
    ax.set_ylim(0, 345)
    ax.set_title("KUR tersalurkan besar, tetapi menjangkau sebagian kecil UMKM")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.03,
        "Debitur KUR 2024 sebanyak 4,94 juta, sementara jumlah UMKM Indonesia puluhan juta unit.\n"
        "Sumber: Kemenko Perekonomian, 2023 sampai 2025.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "kur_target_realisasi.png")


# --------------------------------------------------------------- kredit UMKM
def chart_kredit():
    df = load("kredit_umkm_perbankan.csv")
    pangsa = df[df.pangsa_dari_total_kredit_persen.notna()]
    npl = df[df.npl_persen.notna()]
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.9))
    labels_pangsa = (
        pangsa.periode.str.replace("Desember ", "Des ").str.replace("September ", "Sep ")
    )
    bars = axes[0].bar(
        labels_pangsa,
        pangsa.pangsa_dari_total_kredit_persen,
        color=NAVY,
        width=0.5,
    )
    axes[0].tick_params(axis="x", labelsize=8.5, rotation=20)
    for b, v in zip(bars, pangsa.pangsa_dari_total_kredit_persen):
        axes[0].annotate(
            fmt_id(v) + "%",
            (b.get_x() + b.get_width() / 2, v + 0.4),
            ha="center",
            fontsize=10,
        )
    axes[0].set_ylim(0, 24)
    axes[0].set_title("Pangsa kredit UMKM dari total kredit")
    axes[0].spines[["top", "right"]].set_visible(False)
    bars2 = axes[1].bar(
        ["2022", "2023", "Sep 2024"],
        npl.npl_persen,
        color=GOLD,
        width=0.5,
    )
    for b, v in zip(bars2, npl.npl_persen):
        axes[1].annotate(
            fmt_id(v) + "%",
            (b.get_x() + b.get_width() / 2, v + 0.12),
            ha="center",
            fontsize=10,
        )
    axes[1].set_ylim(0, 4.8)
    axes[1].set_title("NPL kredit UMKM naik")
    axes[1].spines[["top", "right"]].set_visible(False)
    fig.suptitle(
        "Kredit UMKM: pangsa menyusut, risiko naik", fontweight="bold", fontsize=12
    )
    fig.text(
        0.01,
        -0.02,
        "Sumber: Bank Indonesia, dikutip Kontan, Jakarta365, dan Suar.id.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "kredit_umkm_pangsa_npl.png")


# ------------------------------------------------------------ pasar tradisional
def chart_revitalisasi():
    df = load("revitalisasi_pasar_rakyat.csv")
    yr = df[df.realisasi_unit.notna() & (df.tahun <= 2019)].copy()
    yr["kumulatif"] = yr.realisasi_unit.cumsum()
    fig, ax = plt.subplots(figsize=(8.2, 4.5))
    bars = ax.bar(yr.tahun.astype(str), yr.realisasi_unit, color=NAVY, width=0.55)
    for b, v in zip(bars, yr.realisasi_unit):
        ax.annotate(
            fmt_id(v, 0),
            (b.get_x() + b.get_width() / 2, v + 40),
            ha="center",
            fontsize=9.5,
        )
    ax.plot(
        yr.tahun.astype(str),
        yr.kumulatif,
        color=GOLD,
        marker="o",
        linewidth=2,
        label="Kumulatif",
    )
    ax.axhline(5000, color=GRAY, linestyle="--", linewidth=1)
    ax.annotate(
        "Target program 5.000 pasar",
        (0.02, 5050),
        xycoords=("axes fraction", "data"),
        fontsize=9,
        color="#555555",
    )
    ax.set_ylim(0, 5900)
    ax.set_ylabel("Unit pasar")
    ax.set_title("Revitalisasi 2015 sampai 2019 mencapai 5.249 unit, dari 16.175 pasar rakyat")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(
        0.01,
        -0.03,
        "Sekitar dua pertiga pasar rakyat belum tersentuh program sampai 2020 (kumulatif 5.491 unit menurut Wamendag).\n"
        "Sumber: Ditjen Perdagangan Dalam Negeri Kemendag; Wakil Menteri Perdagangan, Desember 2021.",
        fontsize=8,
        color="#555555",
    )
    return save(fig, "revitalisasi_pasar_2015_2019.png")


def main():
    chart_kendala()
    chart_kanal()
    chart_transaksi()
    chart_usaha()
    chart_alasan()
    chart_padi()
    chart_gmv()
    chart_kur()
    chart_kredit()
    chart_revitalisasi()
    print("Selesai. Semua grafik ditulis ke", CH)


if __name__ == "__main__":
    main()
