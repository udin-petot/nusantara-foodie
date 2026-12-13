# Nusantara Foodie

Resep masakan Indonesia untuk anak kos dan pemula: takarannya jelas, alatnya seadanya.

Prototipe untuk mata kuliah Interaksi Manusia dan Komputer. Situsnya statis, tanpa akun dan tanpa pelacak. Resep favorit disimpan di browser pengguna.

## Menjalankan

Butuh Node.js 22 atau lebih baru dan pnpm.

```bash
pnpm install
pnpm dev
```

| Perintah | Guna |
|---|---|
| `pnpm test` | Memeriksa pencarian dan isi resep |
| `pnpm lint` dan `pnpm typecheck` | Memeriksa kode |
| `pnpm build` | Membuat situs statis di folder `out` |

Setiap perubahan di cabang `main` otomatis dites lalu di-deploy ke GitHub Pages.

## Menambah resep

1. Tambahkan resep di `src/data/resep.ts`. Catat sumbernya.
2. Simpan foto 4:3 di `src/foto` dalam dua ukuran: `<slug>.webp` (1200 px) dan `<slug>-kecil.webp` (600 px).
3. Daftarkan foto di `src/data/foto.ts` dan kreditnya di `src/data/kredit.ts`.
4. Jalankan `pnpm test`. Tes gagal kalau ada bahan di langkah yang tidak tercantum di daftar, atau sebaliknya.

## Lisensi foto

Semua foto berasal dari Wikimedia Commons dan dipotong ke rasio 4:3. Pembuat dan lisensi tiap foto ada di `src/data/kredit.ts` dan di halaman Tentang.
