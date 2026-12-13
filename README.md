# Nusantara Foodie

Resep masakan Indonesia untuk anak kos: takaran jelas, alat seadanya, langkah yang bisa
diikuti sambil tangan masih basah.

Prototipe mata kuliah Interaksi Manusia dan Komputer — **HTML, CSS, dan JavaScript biasa**.
Tanpa framework, tanpa build step, tanpa akun, tanpa pelacak.

## Membuka

Dua cara, dua-duanya jalan:

1. **Klik dua kali `index.html`.** Seluruh situs memakai tautan relatif, jadi jalan
   langsung dari folder (`file://`) tanpa server.
2. Atau jalankan server kecil kalau mau menguji lewat `http://`:

   ```bash
   python -m http.server 8080
   ```

   Lalu buka `http://localhost:8080`.

Tidak perlu `npm install`, tidak perlu Node.

## Isi

| Halaman | Berkas |
| --- | --- |
| Beranda | `index.html` |
| Semua resep + pencarian & saringan | `resep/index.html` |
| Detail resep (19 halaman) | `resep/<slug>/index.html` |
| Semua kategori | `kategori/index.html` |
| Daftar per kategori (7 halaman) | `kategori/<slug>/index.html` |
| Resep favorit | `favorit/index.html` |
| Blog & artikel (4 tulisan) | `blog/index.html`, `blog/<slug>/index.html` |
| Tentang + kredit foto | `tentang/index.html` |
| Masuk / daftar (tampilan saja) | `masuk/index.html`, `daftar/index.html` |
| Halaman 404 | `404.html` |

Total 39 halaman. Satu file CSS (`aset/css/gaya.css`), satu file JS
(`aset/js/aplikasi.js`), font disimpan lokal di `aset/font/`.

## Yang berjalan tanpa JavaScript

- Semua halaman bisa dibaca.
- Kategori punya halaman sendiri, jadi saringan kategori tetap bisa dipakai.
- Tautan, gambar, dan struktur konten utuh.

JavaScript menambahkan: pencarian langsung, saringan tanpa pindah halaman, tombol
simpan favorit, centang bahan yang diingat, menu ponsel, dan formulir langganan.

Favorit dan centang bahan disimpan di `localStorage` browser. Tidak ada data yang
dikirim ke mana pun.

## Mengubah isi

Semua data ada di `data/`:

- `data/resep.json` — 19 resep (bahan, langkah, alat, saran, sumber)
- `data/kategori.json` — 7 kategori beserta warna ubinnya
- `data/blog.json` — 4 artikel
- `data/kredit.json` — pembuat & lisensi tiap foto

Halaman HTML dibangun dari data itu oleh `build.py` (Python 3, hanya stdlib):

```bash
python build.py
```

Menambah resep: taruh foto `aset/img/<slug>.webp` (1200×900) dan
`<slug>-kecil.webp` (600×450), tambahkan entri di `data/resep.json` dan
`data/kredit.json`, lalu jalankan `python build.py`.

Kalau tidak mau memakai generator, HTML hasilnya tetap bisa diedit langsung —
tidak ada yang tersembunyi di dalamnya.

## Deploy ke GitHub Pages

Seluruh folder ini adalah situsnya. Dorong ke cabang `main`, lalu di
**Settings → Pages** pilih *Deploy from a branch* → `main` / `/ (root)`.
Tidak ada workflow yang perlu dijalankan.

## Foto

Semua foto dari Wikimedia Commons, dipotong ke rasio 4:3. Pembuat dan lisensi tiap
foto tercantum di halaman **Tentang** (`tentang/index.html#foto`).

## Catatan

Ini prototipe. Halaman masuk dan daftar hanya tampilan — tidak ada server, dan tidak
ada akun yang benar-benar dibuat.
