# Nusantara Foodie

Resep masakan Indonesia untuk anak kos: takaran jelas, alat seadanya, dan daftar bahan
yang selalu dekat dengan langkah memasak.

Prototipe mata kuliah Interaksi Manusia dan Komputer, dibuat dengan **HTML, CSS, dan
JavaScript biasa**. Tanpa framework, tanpa server, tanpa pelacak.

## Membuka

Klik dua kali `index.html`. Semua tautannya relatif, jadi situs jalan langsung dari folder.
Tidak perlu memasang apa pun.

## Isi folder

| Lokasi | Isi |
| --- | --- |
| `index.html` | Beranda |
| `resep/` | Semua resep, pencarian, saringan, dan 19 halaman detail |
| `kategori/` | Semua kategori dan 10 halaman kategori |
| `favorit/` | Resep yang disimpan |
| `blog/` | 9 artikel |
| `tentang/` | Cerita situs dan kredit foto |
| `masuk/`, `daftar/` | Akun (simulasi) |
| `aset/css/gaya.css` | Semua tampilan. Daftar isinya ada di baris paling atas |
| `aset/js/aplikasi.js` | Semua interaksi, dibagi per fitur |
| `data/` | Isi situs: resep, kategori, artikel, kredit foto |
| `build.py` | Menyusun halaman HTML dari `data/` |

## Cara kerjanya

**Kenapa ada `build.py`?** Navbar, kartu resep, dan footer dipakai di 47 halaman. Potongan
itu ditulis sekali di `build.py`, lalu digabung dengan isi dari `data/`. Hasilnya file HTML
biasa. Pengunjung tidak menjalankan Python sama sekali.

**Pencarian.** Setiap kartu menyimpan nama, bahan, dan kategorinya di atribut `data-teks`.
Saat kata kunci diketik, JavaScript mencocokkannya lalu menyembunyikan kartu yang tidak cocok.

**Favorit dan centang bahan.** Disimpan di `localStorage`, yaitu penyimpanan di dalam browser.
Tetap ada setelah halaman dimuat ulang, tetapi tidak pindah ke perangkat lain.

**Akun.** Hanya simulasi. Nama dan email disimpan di `localStorage`. Sandi tidak disimpan dan
tidak diperiksa, karena itu butuh server.

**Berlangganan.** Hanya simulasi. Alamat email tidak dikirim ke mana pun.

## Mengubah isi

1. Ubah file di `data/`.
2. Jalankan `python build.py` (Python 3.12 ke atas).

Jangan mengubah file di `resep/`, `kategori/`, atau `blog/` secara langsung, karena folder itu
ditulis ulang setiap kali `build.py` dijalankan.

Resep baru butuh dua foto di `aset/img/`: `<slug>.webp` (1200x900) dan `<slug>-kecil.webp`
(720x540), ditambah entri di `data/resep.json` dan `data/kredit.json`.

## Foto

Foto resep dari Wikimedia Commons. Pembuat dan lisensinya ada di halaman Tentang. Ikon
kategori, foto dapur, dan gambar hiasan di `aset/img/desain/` diambil dari file desain Figma.
