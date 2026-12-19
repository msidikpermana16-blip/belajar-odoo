# belajar-odoo
# Belajar Odoo

Latihan pengembangan modul Odoo 19 dengan studi kasus perusahaan ritel multi-toko.

## Modul: retail_stock_request
Permintaan stok dari toko ke gudang pusat.

Fitur:
- Alur status: Draft → Diajukan → Disetujui
- Persetujuan otomatis membuat dokumen transfer stok internal
- Hak akses per toko: kepala toko hanya melihat permintaan tokonya sendiri (record rules)
- Hanya manajer permintaan stok yang dapat menyetujui

Teknologi: Python, PostgreSQL, Odoo 19 (ORM, XML views, security groups, record rules)

## Cara menjalankan
Letakkan folder `addons/retail_stock_request` di addons path Odoo 19, lalu pasang modulnya dari menu Apps.
EOF
