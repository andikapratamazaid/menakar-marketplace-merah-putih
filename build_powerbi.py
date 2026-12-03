"""Membangun project Power BI (PBIP) untuk analisis Marketplace Merah Putih.

Mengikuti pola project TransJakartaRidership: model semantik TMDL yang membaca
CSV di ../data_clean/ lewat parameter DataPath, dan definisi report PBIR.
Perbedaan yang disengaja: QuoteStyle.Csv dipakai karena kolom catatan pada CSV
project ini memuat koma di dalam tanda kutip.

Jalankan: python3 build_powerbi.py
"""

import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PB = os.path.join(BASE, "powerbi")
MODEL = os.path.join(PB, "MarketplaceMerahPutih.SemanticModel")
REPORT = os.path.join(PB, "MarketplaceMerahPutih.Report")

# ---------------------------------------------------------------- model spec
# (nama tabel, berkas csv, [(kolom, tipe tmdl, summarizeBy)], transformasi tipe M, [measure])
TABLES = [
    (
        "bps_kendala",
        "kendala_usaha_ecommerce.csv",
        [
            ("tahun_data", "int64", "none"),
            ("kendala", "string", "none"),
            ("persen", "double", "sum"),
            ("publikasi", "string", "none"),
            ("referensi", "string", "none"),
        ],
        '{{"tahun_data", Int64.Type}, {"persen", type number}}',
        [
            ("Total Persen Kendala", "SUM(bps_kendala[persen])", "0.00"),
            (
                "Kendala Permodalan 2024",
                'CALCULATE(SUM(bps_kendala[persen]), FILTER(bps_kendala, bps_kendala[tahun_data] = 2024 && SEARCH("permodalan", bps_kendala[kendala], 1, 0) > 0))',
                "0.00",
            ),
            (
                "Kendala Permodalan 2022",
                'CALCULATE(SUM(bps_kendala[persen]), FILTER(bps_kendala, bps_kendala[tahun_data] = 2022 && SEARCH("permodalan", bps_kendala[kendala], 1, 0) > 0))',
                "0.00",
            ),
        ],
    ),
    (
        "bps_media",
        "media_penjualan_usaha_ecommerce.csv",
        [
            ("tahun_data", "int64", "none"),
            ("media_penjualan", "string", "none"),
            ("persen", "double", "sum"),
            ("publikasi", "string", "none"),
            ("referensi", "string", "none"),
        ],
        '{{"tahun_data", Int64.Type}, {"persen", type number}}',
        [
            ("Total Persen Media", "SUM(bps_media[persen])", "0.00"),
            (
                "Pangsa Marketplace Usaha 2024",
                'CALCULATE(SUM(bps_media[persen]), FILTER(bps_media, bps_media[tahun_data] = 2024 && SEARCH("Marketplace", bps_media[media_penjualan], 1, 0) > 0))',
                "0.00",
            ),
            (
                "Pangsa Pesan Instan 2024",
                'CALCULATE(SUM(bps_media[persen]), FILTER(bps_media, bps_media[tahun_data] = 2024 && SEARCH("pesan instan", bps_media[media_penjualan], 1, 0) > 0))',
                "0.00",
            ),
        ],
    ),
    (
        "bps_usaha",
        "jumlah_usaha_ecommerce.csv",
        [
            ("tahun_data", "int64", "none"),
            ("jumlah_usaha", "int64", "sum"),
            ("pertumbuhan_persen", "double", "none"),
            ("catatan", "string", "none"),
            ("sumber", "string", "none"),
        ],
        '{{"tahun_data", Int64.Type}, {"jumlah_usaha", Int64.Type}, {"pertumbuhan_persen", type number}}',
        [
            ("Total Jumlah Usaha", "SUM(bps_usaha[jumlah_usaha])", "#,0"),
            (
                "Jumlah Usaha 2024",
                "CALCULATE(SUM(bps_usaha[jumlah_usaha]), bps_usaha[tahun_data] = 2024)",
                "#,0",
            ),
        ],
    ),
    (
        "bps_transaksi",
        "nilai_transaksi_per_kanal_2024.csv",
        [
            ("kanal", "string", "none"),
            ("persen_dari_nilai_transaksi", "double", "sum"),
            ("nilai_rp_triliun", "double", "sum"),
            ("publikasi", "string", "none"),
            ("referensi", "string", "none"),
        ],
        '{{"persen_dari_nilai_transaksi", type number}, {"nilai_rp_triliun", type number}}',
        [
            ("Total Nilai Transaksi", "SUM(bps_transaksi[nilai_rp_triliun])", "#,0.00"),
            (
                "Pangsa Nilai Marketplace",
                'CALCULATE(SUM(bps_transaksi[persen_dari_nilai_transaksi]), bps_transaksi[kanal] = "Marketplace")',
                "0.00",
            ),
        ],
    ),
    (
        "bps_alasan",
        "alasan_tidak_berjualan_online.csv",
        [
            ("tahun_data", "int64", "none"),
            ("alasan", "string", "none"),
            ("persen", "double", "sum"),
            ("publikasi", "string", "none"),
            ("referensi", "string", "none"),
        ],
        '{{"tahun_data", Int64.Type}, {"persen", type number}}',
        [("Total Persen Alasan", "SUM(bps_alasan[persen])", "0.00")],
    ),
    (
        "padi_rekam_jejak",
        "padi_umkm_rekam_jejak.csv",
        [
            ("tanggal_klaim", "string", "none"),
            ("jenis_angka", "string", "none"),
            ("nilai", "double", "sum"),
            ("satuan", "string", "none"),
            ("catatan", "string", "none"),
            ("sumber", "string", "none"),
        ],
        '{{"nilai", type number}}',
        [
            ("Total Nilai PaDi", "SUM(padi_rekam_jejak[nilai])", "#,0.00"),
            (
                "GMV Kumulatif PaDi",
                'CALCULATE(SUM(padi_rekam_jejak[nilai]), padi_rekam_jejak[jenis_angka] = "GMV kumulatif")',
                "#,0.00",
            ),
            (
                "GMV Kumulatif PaDi 2026",
                'CALCULATE(SUM(padi_rekam_jejak[nilai]), FILTER(padi_rekam_jejak, padi_rekam_jejak[jenis_angka] = "GMV kumulatif" && padi_rekam_jejak[tanggal_klaim] = "2026-11"))',
                "#,0.00",
            ),
        ],
    ),
    (
        "gmv_pangsa",
        "pangsa_gmv_marketplace.csv",
        [
            ("tahun", "int64", "none"),
            ("platform", "string", "none"),
            ("pangsa_gmv_persen", "double", "sum"),
            ("sumber", "string", "none"),
            ("catatan", "string", "none"),
        ],
        '{{"tahun", Int64.Type}, {"pangsa_gmv_persen", type number}}',
        [
            ("Total Pangsa GMV", "SUM(gmv_pangsa[pangsa_gmv_persen])", "0.00"),
            (
                "Pangsa Shopee 2024",
                'CALCULATE(SUM(gmv_pangsa[pangsa_gmv_persen]), FILTER(gmv_pangsa, gmv_pangsa[tahun] = 2024 && gmv_pangsa[platform] = "Shopee"))',
                "0.00",
            ),
            (
                "Pangsa Tiga Teratas 2024",
                'CALCULATE(SUM(gmv_pangsa[pangsa_gmv_persen]), FILTER(gmv_pangsa, gmv_pangsa[tahun] = 2024 && gmv_pangsa[platform] IN {"Shopee", "Tokopedia", "TikTok Shop"}))',
                "0.00",
            ),
        ],
    ),
    (
        "kur",
        "kur_target_realisasi.csv",
        [
            ("tahun", "int64", "none"),
            ("target_rp_triliun", "double", "sum"),
            ("realisasi_rp_triliun", "double", "sum"),
            ("persen_dari_target", "double", "none"),
            ("jumlah_debitur_juta", "double", "none"),
            ("sumber", "string", "none"),
            ("catatan", "string", "none"),
        ],
        '{{"tahun", Int64.Type}, {"target_rp_triliun", type number}, {"realisasi_rp_triliun", type number}, {"persen_dari_target", type number}, {"jumlah_debitur_juta", type number}}',
        [
            ("Total Target KUR", "SUM(kur[target_rp_triliun])", "#,0.00"),
            ("Total Realisasi KUR", "SUM(kur[realisasi_rp_triliun])", "#,0.00"),
            (
                "Realisasi KUR 2024",
                "CALCULATE(SUM(kur[realisasi_rp_triliun]), kur[tahun] = 2024)",
                "#,0.00",
            ),
            (
                "Capaian KUR 2024",
                "CALCULATE(SUM(kur[persen_dari_target]), kur[tahun] = 2024)",
                "0.00",
            ),
        ],
    ),
    (
        "kredit_umkm",
        "kredit_umkm_perbankan.csv",
        [
            ("periode", "string", "none"),
            ("outstanding_rp_triliun", "double", "sum"),
            ("pertumbuhan_yoy_persen", "double", "none"),
            ("npl_persen", "double", "none"),
            ("pangsa_dari_total_kredit_persen", "double", "none"),
            ("sumber", "string", "none"),
            ("catatan", "string", "none"),
        ],
        '{{"outstanding_rp_triliun", type number}, {"pertumbuhan_yoy_persen", type number}, {"npl_persen", type number}, {"pangsa_dari_total_kredit_persen", type number}}',
        [
            (
                "Total Outstanding Kredit UMKM",
                "SUM(kredit_umkm[outstanding_rp_triliun])",
                "#,0.0",
            )
        ],
    ),
    (
        "pasar_revitalisasi",
        "revitalisasi_pasar_rakyat.csv",
        [
            ("tahun", "int64", "none"),
            ("realisasi_unit", "int64", "sum"),
            ("catatan", "string", "none"),
            ("sumber", "string", "none"),
        ],
        '{{"tahun", Int64.Type}, {"realisasi_unit", Int64.Type}}',
        [("Total Realisasi Revitalisasi", "SUM(pasar_revitalisasi[realisasi_unit])", "#,0")],
    ),
    (
        "pasar_tradisional",
        "pasar_tradisional_bps.csv",
        [
            ("tahun_data", "int64", "none"),
            ("uraian", "string", "none"),
            ("jumlah", "int64", "sum"),
            ("persen", "double", "none"),
            ("sumber", "string", "none"),
        ],
        '{{"tahun_data", Int64.Type}, {"jumlah", Int64.Type}, {"persen", type number}}',
        [("Total Jumlah Pasar BPS", "SUM(pasar_tradisional[jumlah])", "#,0")],
    ),
]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def table_tmdl(name, csv, columns, typed, measures):
    lines = [f"table {name}", ""]
    for col, dtype, summ in columns:
        lines += [
            f"\tcolumn {col}",
            f"\t\tdataType: {dtype}",
            f"\t\tsummarizeBy: {summ}",
            f"\t\tsourceColumn: {col}",
            "",
        ]
    for mname, dax, fmt in measures:
        lines += [f"\tmeasure '{mname}' = {dax}", f"\t\tformatString: {fmt}", ""]
    lines += [
        f"\tpartition {name} = m",
        "\t\tmode: import",
        "\t\tsource =",
        "\t\t\t\tlet",
        f'\t\t\t\t\tSource = Csv.Document(File.Contents(DataPath & "\\\\{csv}"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),',
        "\t\t\t\t\tPromoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),",
        f"\t\t\t\t\tTyped = Table.TransformColumnTypes(Promoted, {{{typed}}})",
        "\t\t\t\tin",
        "\t\t\t\t\tTyped",
        "",
    ]
    return "\n".join(lines)


def build_model():
    write(
        os.path.join(PB, "MarketplaceMerahPutih.pbip"),
        json.dumps(
            {
                "version": "1.0",
                "artifacts": [
                    {"report": {"path": "MarketplaceMerahPutih.Report"}},
                    {"dataset": {"path": "MarketplaceMerahPutih.SemanticModel"}},
                ],
                "settings": {"enableAutoRecovery": True},
            },
            indent=2,
        ),
    )
    write(
        os.path.join(MODEL, "definition.pbism"),
        json.dumps({"version": "4.0", "settings": {}}, indent=2),
    )
    write(
        os.path.join(MODEL, "definition", "database.tmdl"),
        "database\n\tcompatibilityLevel: 1600\n",
    )
    tables_dir = os.path.join(MODEL, "definition", "tables")
    for name, csv, columns, typed, measures in TABLES:
        write(
            os.path.join(tables_dir, f"{name}.tmdl"),
            table_tmdl(name, csv, columns, typed, measures),
        )
    refs = "\n".join(f"ref table {t[0]}" for t in TABLES)
    order = json.dumps(["DataPath"] + [t[0] for t in TABLES])
    model = (
        "model Model\n"
        "\tculture: en-US\n"
        "\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
        "\tsourceQueryCulture: en-US\n"
        "\n"
        f"{refs}\n"
        "\n"
        'expression DataPath = "C:\\\\REPLACE_ME\\\\marketplace-merah-putih-critique\\\\data_clean" '
        'meta [IsParameterQuery = true, Type = "Text", IsParameterQueryRequired = true]\n'
        "\n"
        f"annotation PBI_QueryOrder = {order}\n"
    )
    write(os.path.join(MODEL, "definition", "model.tmdl"), model)


# --------------------------------------------------------------- report spec
SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.0.0/schema.json"
SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.0.0/schema.json"


def proj_col(table, col, native):
    return {
        "field": {
            "Column": {
                "Expression": {"SourceRef": {"Source": table}},
                "Property": col,
            }
        },
        "queryRef": f"{table}.{col}",
        "nativeQueryRef": native,
        "active": True,
    }


def proj_meas(table, meas, native):
    return {
        "field": {
            "Measure": {
                "Expression": {"SourceRef": {"Source": table}},
                "Property": meas,
            }
        },
        "queryRef": f"{table}.{meas}",
        "nativeQueryRef": native,
        "active": True,
    }


def sort_by(field_proj, direction):
    return {
        "sortDefinition": {
            "sort": [{"field": field_proj["field"], "direction": direction}],
            "isDefaultSort": True,
        }
    }


def visual(name, vtype, x, y, w, h, tab, title, query_state, extra=None):
    v = {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": 0, "height": h, "width": w, "tabOrder": tab},
        "visual": {
            "visualType": vtype,
            "query": {"queryState": query_state},
            "drillFilterOtherVisuals": True,
            "hasDefaultSort": False,
            "visualContainerObjects": {
                "title": [
                    {
                        "properties": {
                            "show": {"expr": {"Literal": {"Value": "true"}}},
                            "text": {"expr": {"Literal": {"Value": f"'{title}'"}}},
                        }
                    }
                ]
            },
        },
    }
    if extra:
        v["visual"].update(extra)
    return v


def card(name, x, y, w, tab, table, meas, title):
    return visual(
        name, "card", x, y, w, 120, tab, title,
        {"Values": {"projections": [proj_meas(table, meas, meas)]}},
    )


def bar_series(name, x, y, w, h, tab, table, cat_col, cat_native, series_col,
               series_native, meas, title, horizontal=True):
    qs = {
        "Category": {"projections": [proj_col(table, cat_col, cat_native)]},
        "Series": {"projections": [proj_col(table, series_col, series_native)]},
        "Y": {"projections": [proj_meas(table, meas, meas)]},
    }
    return visual(
        name, "clusteredBarChart" if horizontal else "clusteredColumnChart",
        x, y, w, h, tab, title, qs,
        extra=sort_by(proj_col(table, cat_col, cat_native), "Ascending"),
    )


def bar_simple(name, x, y, w, h, tab, table, cat_col, cat_native, meas, title,
               vtype="clusteredBarChart"):
    qs = {
        "Category": {"projections": [proj_col(table, cat_col, cat_native)]},
        "Y": {"projections": [proj_meas(table, meas, meas)]},
    }
    return visual(
        name, vtype, x, y, w, h, tab, title, qs,
        extra=sort_by(proj_meas(table, meas, meas), "Descending"),
    )


def col_multi(name, x, y, w, h, tab, table, cat_col, cat_native, measures, title):
    qs = {
        "Category": {"projections": [proj_col(table, cat_col, cat_native)]},
        "Y": {"projections": [proj_meas(table, m, m) for m in measures]},
    }
    return visual(
        name, "clusteredColumnChart", x, y, w, h, tab, title, qs,
        extra=sort_by(proj_col(table, cat_col, cat_native), "Ascending"),
    )


def line_chart(name, x, y, w, h, tab, table, cat_col, cat_native, meas, title):
    qs = {
        "Category": {"projections": [proj_col(table, cat_col, cat_native)]},
        "Y": {"projections": [proj_meas(table, meas, meas)]},
    }
    return visual(
        name, "lineChart", x, y, w, h, tab, title, qs,
        extra=sort_by(proj_col(table, cat_col, cat_native), "Ascending"),
    )


def donut(name, x, y, w, h, tab, table, cat_col, cat_native, meas, title):
    qs = {
        "Category": {"projections": [proj_col(table, cat_col, cat_native)]},
        "Y": {"projections": [proj_meas(table, meas, meas)]},
    }
    return visual(name, "donutChart", x, y, w, h, tab, title, qs)


def table_visual(name, x, y, w, h, tab, projections, title):
    return visual(
        name, "table", x, y, w, h, tab, title,
        {"Values": {"projections": projections}},
    )


def slicer(name, x, y, w, h, tab, table, col, native, title):
    return visual(
        name, "slicer", x, y, w, h, tab, title,
        {"Values": {"projections": [proj_col(table, col, native)]}},
    )


PAGES = [
    (
        "overviewPage000001",
        "Gambaran Umum",
        [
            card("ovCardModal00001", 20, 20, 300, 0, "bps_kendala",
                 "Kendala Permodalan 2024", "Kendala permodalan 2024 (%)"),
            card("ovCardKanal00001", 340, 20, 300, 1, "bps_media",
                 "Pangsa Marketplace Usaha 2024", "Usaha memakai marketplace 2024 (%)"),
            card("ovCardNilai00001", 660, 20, 300, 2, "bps_transaksi",
                 "Pangsa Nilai Marketplace", "Pangsa nilai transaksi marketplace 2024 (%)"),
            card("ovCardUsaha00001", 980, 20, 280, 3, "bps_usaha",
                 "Jumlah Usaha 2024", "Usaha e-commerce 2024"),
            bar_series("ovBarMedia00001", 20, 170, 620, 330, 4, "bps_media",
                       "media_penjualan", "Media Penjualan", "tahun_data", "Tahun",
                       "Total Persen Media", "Kanal penjualan usaha e-commerce (%)"),
            bar_simple("ovColUsaha00001", 660, 170, 600, 330, 5, "bps_usaha",
                       "tahun_data", "Tahun", "Total Jumlah Usaha",
                       "Jumlah usaha e-commerce", vtype="clusteredColumnChart"),
            slicer("ovSlicerThn0001", 20, 520, 300, 160, 6, "bps_media",
                   "tahun_data", "Tahun", "Tahun data"),
        ],
    ),
    (
        "kendalaPage000001",
        "Kendala Usaha",
        [
            bar_series("keBarKendala001", 20, 20, 820, 420, 0, "bps_kendala",
                       "kendala", "Kendala", "tahun_data", "Tahun",
                       "Total Persen Kendala", "Kendala yang dihadapi usaha e-commerce (%)"),
            card("keCardModal2022", 860, 20, 400, 1, "bps_kendala",
                 "Kendala Permodalan 2022", "Kendala permodalan 2022 (%)"),
            card("keCardModal2024", 860, 160, 400, 2, "bps_kendala",
                 "Kendala Permodalan 2024", "Kendala permodalan 2024 (%)"),
            table_visual(
                "keTableKendal1", 860, 300, 400, 380, 3,
                [
                    proj_col("bps_kendala", "kendala", "Kendala"),
                    proj_col("bps_kendala", "tahun_data", "Tahun"),
                    proj_meas("bps_kendala", "Total Persen Kendala", "Persen"),
                ],
                "Rincian kendala BPS",
            ),
        ],
    ),
    (
        "kanalPage0000001",
        "Kanal Penjualan dan Transaksi",
        [
            bar_series("kaBarMedia00001", 20, 20, 620, 330, 0, "bps_media",
                       "media_penjualan", "Media Penjualan", "tahun_data", "Tahun",
                       "Total Persen Media", "Kanal penjualan usaha e-commerce (%)"),
            donut("kaDonutNilai001", 660, 20, 600, 330, 1, "bps_transaksi",
                  "kanal", "Kanal", "Total Nilai Transaksi",
                  "Nilai transaksi per kanal 2024 (Rp triliun)"),
            bar_simple("kaBarAlasan0001", 20, 370, 1240, 310, 2, "bps_alasan",
                       "alasan", "Alasan", "Total Persen Alasan",
                       "Alasan tidak berjualan online 2022 (%)"),
        ],
    ),
    (
        "fondasiPage00001",
        "Fondasi dan Pasar",
        [
            bar_series("foBarGmv0000001", 20, 20, 620, 330, 0, "gmv_pangsa",
                       "platform", "Platform", "tahun", "Tahun",
                       "Total Pangsa GMV", "Pangsa GMV platform (%, estimasi Momentum Works)"),
            slicer("foSlicerGmv001", 660, 20, 280, 160, 1, "gmv_pangsa",
                   "tahun", "Tahun", "Tahun pangsa GMV"),
            card("foCardShopee001", 660, 200, 280, 2, "gmv_pangsa",
                 "Pangsa Shopee 2024", "Pangsa Shopee 2024 (%)"),
            card("foCardTop300001", 960, 200, 300, 3, "gmv_pangsa",
                 "Pangsa Tiga Teratas 2024", "Tiga pemain teratas 2024 (%)"),
            col_multi("foColKur0000001", 20, 370, 620, 310, 4, "kur",
                      "tahun", "Tahun", ["Total Target KUR", "Total Realisasi KUR"],
                      "KUR: target dan realisasi (Rp triliun)"),
            line_chart("foLinePadi00001", 660, 370, 600, 310, 5, "padi_rekam_jejak",
                       "tanggal_klaim", "Tanggal Klaim", "GMV Kumulatif PaDi",
                       "GMV kumulatif PaDi UMKM (Rp triliun)"),
        ],
    ),
    (
        "pasarPage0000001",
        "Pasar Tradisional",
        [
            bar_simple("paColRevital01", 20, 20, 620, 330, 0, "pasar_revitalisasi",
                       "tahun", "Tahun", "Total Realisasi Revitalisasi",
                       "Revitalisasi pasar rakyat per tahun (unit)",
                       vtype="clusteredColumnChart"),
            card("paCardRevital1", 660, 20, 600, 1, "pasar_revitalisasi",
                 "Total Realisasi Revitalisasi", "Total unit terekam direvitalisasi"),
            table_visual(
                "paTablePasar01", 660, 170, 600, 510, 2,
                [
                    proj_col("pasar_tradisional", "uraian", "Uraian"),
                    proj_col("pasar_tradisional", "jumlah", "Jumlah"),
                    proj_col("pasar_tradisional", "persen", "Persen"),
                ],
                "Profil pasar BPS (2018) dan direktori (2017)",
            ),
            table_visual(
                "paTableRevita1", 20, 370, 620, 310, 3,
                [
                    proj_col("pasar_revitalisasi", "tahun", "Tahun"),
                    proj_col("pasar_revitalisasi", "realisasi_unit", "Realisasi Unit"),
                ],
                "Rincian revitalisasi per tahun",
            ),
        ],
    ),
]


def build_report():
    write(
        os.path.join(REPORT, "definition.pbir"),
        json.dumps(
            {
                "version": "4.0",
                "datasetReference": {
                    "byPath": {"path": "../MarketplaceMerahPutih.SemanticModel"}
                },
            },
            indent=2,
        ),
    )
    write(
        os.path.join(REPORT, "definition", "report.json"),
        json.dumps(
            {
                "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/2.0.0/schema.json",
                "name": "MarketplaceMerahPutih",
                "themeCollection": {
                    "baseTheme": {"name": "CY24SU10", "type": "SharedResources"}
                },
                "settings": {
                    "useStylableVisualContainerHeader": True,
                    "defaultVisualContainerHeight": 200,
                    "defaultVisualContainerWidth": 320,
                },
                "layoutOptimization": 0,
            },
            indent=2,
        ),
    )
    pages_dir = os.path.join(REPORT, "definition", "pages")
    write(
        os.path.join(pages_dir, "pages.json"),
        json.dumps(
            {
                "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
                "pageOrder": [p[0] for p in PAGES],
                "activePageName": PAGES[0][0],
            },
            indent=2,
        ),
    )
    for page_name, display, visuals in PAGES:
        write(
            os.path.join(pages_dir, page_name, "page.json"),
            json.dumps(
                {
                    "$schema": SCHEMA_PAGE,
                    "name": page_name,
                    "displayName": display,
                    "displayOption": "FitToPage",
                    "height": 720,
                    "width": 1280,
                    "visualInteractions": [],
                },
                indent=2,
            ),
        )
        for v in visuals:
            write(
                os.path.join(pages_dir, page_name, "visuals", v["name"], "visual.json"),
                json.dumps(v, indent=2),
            )


def validate():
    n_json = 0
    for root, _dirs, files in os.walk(PB):
        for fn in files:
            p = os.path.join(root, fn)
            if fn.endswith(".json") or fn.endswith(".pbip") or fn.endswith(".pbism"):
                with open(p, encoding="utf-8") as f:
                    json.load(f)
                n_json += 1
    n_tmdl = 0
    for root, _dirs, files in os.walk(MODEL):
        for fn in files:
            if fn.endswith(".tmdl"):
                text = open(os.path.join(root, fn), encoding="utf-8").read()
                assert "\t" in text or fn == "database.tmdl"
                n_tmdl += 1
    model_text = open(os.path.join(MODEL, "definition", "model.tmdl")).read()
    for name, *_rest in TABLES:
        assert f"ref table {name}" in model_text, name
        assert os.path.exists(os.path.join(MODEL, "definition", "tables", f"{name}.tmdl"))
    n_visuals = sum(len(p[2]) for p in PAGES)
    print(f"Validasi OK: {n_json} berkas JSON terparse, {n_tmdl} berkas TMDL, "
          f"{len(TABLES)} tabel, {len(PAGES)} halaman, {n_visuals} visual.")


if __name__ == "__main__":
    build_model()
    build_report()
    validate()
