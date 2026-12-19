#!/usr/bin/env python3
"""Penyusun halaman Nusantara Foodie.

Jalankan: python build.py  (Python 3.12 ke atas, tanpa pustaka tambahan)

Kenapa ada file ini? Navbar, kartu resep, dan footer muncul di puluhan halaman.
Supaya tidak disalin satu-satu, potongan HTML itu ditulis sekali di sini, lalu
digabung dengan isi dari folder data/. Hasilnya file .html biasa. Situsnya
sendiri tidak membutuhkan Python sama sekali.
"""
import html
import json
import shutil
from datetime import date
from pathlib import Path

AKAR = Path(__file__).parent
SITUS = "Nusantara Foodie"
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]


def baca(nama: str):
    return json.loads((AKAR / "data" / nama).read_text(encoding="utf-8"))


resep = baca("resep.json")
kategori = baca("kategori.json")
blog = baca("blog.json")
kredit = baca("kredit.json")

peta_resep = {r["slug"]: r for r in resep}
nama_kategori = {k["slug"]: k["nama"] for k in kategori}


# --- Alat bantu -------------------------------------------------------------
def e(teks) -> str:
    """Amankan teks sebelum masuk ke HTML."""
    return html.escape(str(teks), quote=True)


def berkas(d: int, jalur: str) -> str:
    """Alamat relatif ke CSS, JS, dan gambar. d = kedalaman folder halaman."""
    return "../" * d + jalur


def ke(d: int, jalur: str = "") -> str:
    """Tautan ke halaman lain. Selalu menyebut index.html supaya situs tetap
    jalan saat dibuka langsung dari folder, tanpa server."""
    dasar, _, bagian = jalur.partition("#")
    return "../" * d + dasar + "index.html" + (f"#{bagian}" if bagian else "")


def waktu(menit: int) -> str:
    jam, sisa = divmod(menit, 60)
    if not jam:
        return f"{sisa} menit"
    return f"{jam} jam" + (f" {sisa} menit" if sisa else "")


def total_menit(r: dict) -> int:
    """Waktu memasak + waktu menunggu. Dipakai di semua kartu dan saringan."""
    return r["menit"] + (r.get("tunggu") or 0)


def tanggal(iso: str) -> str:
    t = date.fromisoformat(iso)
    return f"{t.day} {BULAN[t.month - 1]} {t.year}"


def lama_baca(p: dict) -> str:
    kata = sum(len(b["isi"].split()) for b in p["isi"])
    return f"{max(1, round(kata / 180))} menit baca"


# --- Ikon -------------------------------------------------------------------
GARIS = {
    "hati": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21.2l7.8-7.7 1.1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    "kanan": '<path d="m9 5 7 7-7 7"/>',
    "kiri": '<path d="m15 5-7 7 7 7"/>',
    "rumah": '<path d="M4 10.5 12 4l8 6.5V20h-5.5v-5.5h-5V20H4z"/>',
    "buku": '<path d="M12 6.5C10 5 7.5 4.5 4 4.5v13.5c3.5 0 6 .5 8 2 2-1.5 4.5-2 8-2V4.5c-3.5 0-6 .5-8 2z"/><path d="M12 6.5V20"/>',
    "artikel": '<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M9 8.5h6M9 12h6M9 15.5h3.5"/>',
    "info": '<circle cx="12" cy="12" r="8.5"/><path d="M12 11.5v4.5M12 8h.01"/>',
    "tutup": '<path d="M6 6l12 12M18 6 6 18"/>',
    "cetak": '<path d="M7 8V3h10v5"/><rect x="3" y="8" width="18" height="9" rx="2"/><path d="M7 14h10v7H7z"/>',
    "bagikan": '<path d="M12 15V3"/><path d="m7.5 7.5 4.5-4.5 4.5 4.5"/><path d="M8 11H5v10h14V11h-3"/>',
    "mata": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}
ISI = {
    "jam": '<path d="M9 1.5h6v2H9z"/><path fill-rule="evenodd" d="M12 5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zm3.9 4.3-3.1 5.1a1 1 0 1 1-1.3-1.2z"/>',
    "garpu": '<path d="M5 2h1.6v6H8V2h1.6v6H11V2h1.5v7.5c0 1.700-1 2.800-2.400 3.200V22H7.400v-9.300C6 12.300 5 11.200 5 9.500z"/><path d="M19.500 2v20H17v-7.500h-2.500V8c0-3.500 2.200-6 5-6z"/>',
    "wajan": '<path d="M2 9h14l5.300-2.200.900 2.100L16 11.500A7 7 0 0 1 9 18 7 7 0 0 1 2 11z"/>',
}


def ikon(nama: str) -> str:
    if nama in ISI:
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{ISI[nama]}</svg>'
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{GARIS[nama]}</svg>')


# --- Komponen ---------------------------------------------------------------
def foto(nama: str, alt: str, d: int, sizes: str = "", muat: str = 'loading="lazy"') -> str:
    """Foto dengan dua ukuran: -kecil (720 px) dan penuh (1200 px).
    Tanpa sizes, hanya versi kecil yang dipakai. Dengan sizes, browser memilih
    sendiri ukuran yang pas dengan lebar layarnya, supaya hemat kuota."""
    if nama.startswith("desain/"):  # gambar dari Figma hanya punya satu ukuran
        return f'<img src="{berkas(d, f"aset/img/{nama}.webp")}" alt="{e(alt)}" width="843" height="312" {muat}>'
    kecil = berkas(d, f"aset/img/{nama}-kecil.webp")
    besar = berkas(d, f"aset/img/{nama}.webp")
    pilihan = f'srcset="{kecil} 720w, {besar} 1200w" sizes="{sizes}" ' if sizes else ""
    return f'<img src="{kecil}" {pilihan}alt="{e(alt)}" width="1200" height="900" {muat}>'


def tombol_hati(r: dict) -> str:
    return (f'<button class="hati" type="button" data-hati="{r["slug"]}" data-judul="{e(r["judul"])}" '
            f'aria-pressed="false" aria-label="Simpan {e(r["judul"])} ke favorit">{ikon("hati")}</button>')


SEGERA = 'fetchpriority="high"'  # untuk foto yang langsung terlihat saat halaman dibuka
NANTI = 'loading="lazy"'


def kartu(r: dict, d: int, tingkat: str = "h3", rapat: bool = False, muat: str = NANTI) -> str:
    return f"""<article class="kartu{' kartu--rapat' if rapat else ''}">
  <div class="kartu__foto">{foto(r['slug'], r['alt'], d, muat=muat)}</div>
  {tombol_hati(r)}
  <{tingkat} class="kartu__judul"><a href="{ke(d, f"resep/{r['slug']}/")}">{e(r['judul'])}</a></{tingkat}>
  <ul class="kartu__info">
    <li>{ikon('jam')}{waktu(total_menit(r))}</li>
    <li>{ikon('garpu')}{e(nama_kategori[r['kategori'][0]])}</li>
    <li class="kartu__alat">{ikon('wajan')}{e(' + '.join(r['alatMasak']))}</li>
  </ul>
</article>"""


def kartu_lebar(r: dict, d: int) -> str:
    return f"""<article class="kartu-lebar">
  <div class="kartu-lebar__foto">{foto(r['slug'], r['alt'], d, '(min-width: 621px) 620px, 340px')}</div>
  {tombol_hati(r)}
  <div class="kartu-lebar__isi">
    <h3>{e(r['judul'])}</h3>
    <p>{e(r['ringkasan'])}</p>
    <div class="kartu-lebar__kaki">
      <span>{waktu(total_menit(r))} · {e(r['porsi'])}</span>
      <a class="tombol tombol--garis tombol--kecil" href="{ke(d, f"resep/{r['slug']}/")}" aria-label="Lihat resep {e(r['judul'])}">Lihat resep</a>
    </div>
  </div>
</article>"""


def geser(judul: str, isi: list[str]) -> str:
    """Baris kartu yang bisa digeser, dengan tombol kiri dan kanan."""
    return f"""<section class="geser" data-geser aria-label="{e(judul)}">
  <div class="geser__kepala">
    <h2>{e(judul)}</h2>
    <div class="geser__tombol">
      <button type="button" data-arah="-1" aria-label="Geser ke kiri">{ikon('kiri')}</button>
      <button type="button" data-arah="1" aria-label="Geser ke kanan">{ikon('kanan')}</button>
    </div>
  </div>
  <ul class="geser__jalur" data-jalur>{''.join(f'<li>{x}</li>' for x in isi)}</ul>
</section>"""


def promo(d: int) -> str:
    return f"""<a class="promo" href="{ke(d, 'kategori/sayuran/')}">
  <span class="promo__judul">Jangan lupa makan makanan sehat</span>
  <img src="{berkas(d, 'aset/img/desain/piring-sehat.webp')}" alt="" loading="lazy" width="202" height="202">
  <span class="promo__ajakan">Lihat resep sayuran</span>
</a>"""


def ubin(k: dict, d: int) -> str:
    jumlah = sum(k["slug"] in r["kategori"] for r in resep)
    return f"""<li><a class="ubin" href="{ke(d, f"kategori/{k['slug']}/")}" style="--warna:{k['warna']}">
  <img src="{berkas(d, f"aset/img/desain/kategori-{k['slug']}.webp")}" alt="" width="180" height="150">
  <span class="ubin__nama">{e(k['nama'])}</span>
  <span class="ubin__jumlah">{jumlah} resep</span>
</a></li>"""


def kolom_cari(d: int, halaman_ini: str, label: str, contoh: str) -> str:
    return f"""<form class="cari" role="search" action="{ke(d, halaman_ini)}" method="get">
  <label class="sr-only" for="cari">{label}</label>
  <input id="cari" type="search" name="cari" data-cari placeholder="{contoh}" autocomplete="off">
  <button class="tombol" type="submit">Cari</button>
</form>"""


def remah(d: int, *jalur: tuple[str, str], akhir: str) -> str:
    tautan = "".join(f'<li><a href="{ke(d, j)}">{e(n)}</a></li>' for n, j in jalur)
    return f'<nav class="remah" aria-label="Lokasi halaman"><ol>{tautan}<li aria-current="page">{e(akhir)}</li></ol></nav>'


def penulis(keterangan: str) -> str:
    return f"""<div class="penulis"><span class="penulis__inisial" aria-hidden="true">BM</span>
  <p><strong>Bagus Maulana</strong><br>{keterangan}</p></div>"""


def langganan(d: int) -> str:
    def gambar(nama: str) -> str:
        return berkas(d, f"aset/img/desain/langganan-{nama}.webp")
    return f"""<section class="isi seksi">
  <div class="langganan">
    <img class="langganan__kiri" src="{gambar('kiri')}" alt="" loading="lazy" width="344" height="207">
    <img class="langganan__daun" src="{gambar('daun')}" alt="" loading="lazy" width="81" height="102">
    <img class="langganan__kanan" src="{gambar('kanan')}" alt="" loading="lazy" width="240" height="232">
    <h2>Kelezatan langsung di email kamu</h2>
    <p>Dapatkan inspirasi resep terbaru, tips memasak praktis, dan ide menu lezat.</p>
    <form data-langganan>
      <label class="sr-only" for="surel">Alamat email</label>
      <input id="surel" type="email" placeholder="Alamat email kamu" autocomplete="email" required>
      <button class="tombol" type="submit">Berlangganan</button>
    </form>
    <p class="langganan__kabar" role="status" data-kabar-langganan></p>
  </div>
</section>"""


def panel_akun(d: int, mode: str, di_dialog: bool) -> str:
    """Kotak Masuk / Buat akun. Dipakai di dialog dan di halaman sendiri."""
    daftar = mode == "daftar"
    judul = "Buat akun" if daftar else "Masuk"
    h = "h2" if di_dialog else "h1"

    def sandi(nama: str, label: str, isi_otomatis: str) -> str:
        return f"""<label class="isian"><span>{label}</span>
        <span class="isian__sandi"><input type="password" name="{nama}" autocomplete="{isi_otomatis}" minlength="8" required>
        <button type="button" data-lihat-sandi aria-pressed="false" aria-label="Tampilkan {label.lower()}">{ikon('mata')}</button></span></label>"""

    nama = ulang = ""
    if daftar:
        nama = '<label class="isian"><span>Nama lengkap</span><input type="text" name="nama" autocomplete="name" required></label>'
        ulang = sandi("ulang", "Ulangi sandi", "new-password")
        pindah = f'Sudah punya akun? <a href="{ke(d, "masuk/")}" data-buka-akun="masuk">Masuk</a>'
    else:
        pindah = f'Belum punya akun? <a href="{ke(d, "daftar/")}" data-buka-akun="daftar">Buat akun</a>'
    tutup = f'<button class="akun__tutup" type="button" data-tutup aria-label="Tutup">{ikon("tutup")}</button>' if di_dialog else ""
    return f"""<div class="akun" data-panel="{mode}">
  <div class="akun__kiri">
    <p class="logo">Nusantara Foodie<span>.</span></p>
    <p class="akun__slogan">Resep Nusantara untuk dapur kosmu</p>
    <img src="{berkas(d, 'aset/img/desain/piring-nasi.webp')}" alt="" loading="lazy" width="402" height="400">
  </div>
  <div class="akun__kanan">
    {tutup}
    <{h}>{judul}</{h}>
    <p class="akun__ket">{'Simpan resep favoritmu dengan namamu.' if daftar else 'Lanjutkan menyimpan resep favoritmu.'}</p>
    <form data-form-akun="{mode}">
      {nama}
      <label class="isian"><span>Email</span><input type="email" name="email" autocomplete="email" required></label>
      {sandi("sandi", "Sandi", "new-password" if daftar else "current-password")}
      {ulang}
      <p class="akun__salah" role="alert" data-salah hidden></p>
      <button class="tombol" type="submit">{judul}</button>
    </form>
    <p class="akun__pindah">{pindah}</p>
    <p class="akun__catatan">Ini prototipe. Nama dan email hanya disimpan di browser ini, dan sandi tidak disimpan sama sekali. Jangan pakai sandi aslimu.</p>
  </div>
</div>"""


def segel(nomor: int) -> str:
    garis = "".join(f'<path d="M75 9v10" transform="rotate({sudut} 75 75)"/>' for sudut in range(90, 271, 12))
    return f"""<div class="segel" aria-hidden="true"><svg viewBox="0 0 150 150">
  <circle cx="75" cy="75" r="75" fill="#000"/><circle cx="75" cy="75" r="40" fill="#fff"/>
  <path id="lingkar-{nomor}" d="M21 75a54 54 0 0 1 108 0" fill="none"/>
  <text fill="#fff" font-size="13" font-weight="600" letter-spacing="1.5" text-anchor="middle"><textPath href="#lingkar-{nomor}" startOffset="50%">RESEP PILIHAN</textPath></text>
  <g stroke="#fff" stroke-width="1.2">{garis}</g>
</svg><img src="aset/img/desain/jempol.webp" alt="" width="58" height="60"></div>"""


def slide_populer(r: dict, nomor: int, jumlah: int) -> str:
    """Satu slide resep populer di bagian atas beranda."""
    muat = SEGERA if nomor == 1 else 'loading="lazy" fetchpriority="low"'
    return f"""<li class="hero" aria-label="{nomor} dari {jumlah}">
  <div class="hero__teks">
    <p class="hero__label">{ikon('garpu')}Resep populer</p>
    <h2>{e(r['judul'])}</h2>
    <p class="hero__ringkas">{e(r['ringkasan'])}</p>
    <ul class="hero__info">
      <li>{ikon('jam')}{waktu(total_menit(r))}</li>
      <li>{ikon('garpu')}{e(nama_kategori[r['kategori'][0]])}</li>
      <li>{ikon('wajan')}{e(' + '.join(r['alatMasak']))}</li>
    </ul>
    <div class="hero__kaki">
      {penulis('12 Desember 2026')}
      <a class="tombol" href="{ke(0, f"resep/{r['slug']}/")}" aria-label="Lihat resep {e(r['judul'])}">Lihat resep{ikon('kanan')}</a>
    </div>
  </div>
  <div class="hero__foto">{foto(r['slug'], r['alt'], 0, '(min-width: 1000px) 860px, (min-width: 621px) 90vw, 340px', muat)}</div>
  {segel(nomor)}
</li>"""


# --- Kerangka ---------------------------------------------------------------
def halaman(*, judul: str, ket: str, d: int, aktif: str, isi: str, pakai_langganan: bool = False) -> str:
    menu = [("beranda", "Beranda", ""), ("resep", "Resep", "resep/"),
            ("blog", "Blog", "blog/"), ("tentang", "Tentang kami", "tentang/")]
    sekarang = ' aria-current="page"'
    tautan = "".join(f'<a href="{ke(d, jalur)}"{sekarang if kunci == aktif else ""}>{nama}</a>'
                     for kunci, nama, jalur in menu)
    kaki_jelajah = "".join(f'<li><a href="{ke(d, jalur)}">{nama}</a></li>' for _, nama, jalur in menu)
    kaki_kategori = "".join(f'<li><a href="{ke(d, f"kategori/{k["slug"]}/")}">{e(k["nama"])}</a></li>' for k in kategori[:7])
    kaki_kategori += f'<li><a href="{ke(d, "kategori/")}">Lihat semua</a></li>'
    # Navbar bawah untuk HP dan tablet.
    tab = [("beranda", "Beranda", "", "rumah"), ("resep", "Resep", "resep/", "buku"),
           ("favorit", "Favorit", "favorit/", "hati"), ("blog", "Blog", "blog/", "artikel"),
           ("tentang", "Tentang", "tentang/", "info")]
    angka = '<span class="nav__angka" data-jumlah-favorit hidden></span>'
    tautan_tab = "".join(
        f'<a href="{ke(d, jalur)}"{sekarang if kunci == aktif else ""}{" data-tautan-favorit" if kunci == "favorit" else ""}>'
        f'<span class="tab__ikon">{ikon(gambar)}{angka if kunci == "favorit" else ""}</span>{nama}</a>'
        for kunci, nama, jalur, gambar in tab)
    dialog = "" if aktif == "masuk" else f"""
<dialog class="dialog-akun" data-dialog-akun aria-label="Akun">
{panel_akun(d, "masuk", True)}
{panel_akun(d, "daftar", True)}
</dialog>"""
    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(judul)}</title>
<meta name="description" content="{e(ket)}">
<meta property="og:title" content="{e(judul)}">
<meta property="og:description" content="{e(ket)}">
<meta property="og:locale" content="id_ID">
<link rel="icon" href="{berkas(d, 'aset/ikon.svg')}" type="image/svg+xml">
<link rel="preload" href="{berkas(d, 'aset/font/inter-var.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{berkas(d, 'aset/font/lobster-400.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{berkas(d, 'aset/css/gaya.css')}">
<script src="{berkas(d, 'aset/js/aplikasi.js')}" defer></script>
<script type="speculationrules">{{"prefetch": [{{"where": {{"href_matches": "/nusantara-foodie/*"}}, "eagerness": "moderate"}}]}}</script>
</head>
<body data-akar="{'../' * d}">
<a class="lewati" href="#isi">Langsung ke isi</a>

<header class="isi kepala">
  <div class="nav">
    <a class="logo" href="{ke(d)}">Nusantara Foodie<span>.</span></a>
    <nav class="nav__menu" aria-label="Menu utama">{tautan}</nav>
    <div class="nav__aksi">
      <a class="nav__hati" href="{ke(d, 'favorit/')}"{sekarang if aktif == 'favorit' else ''} aria-label="Favorit" data-tautan-favorit>
        <span class="nav__bulat">{ikon('hati')}</span>{angka}
      </a>
      <div class="nav__akun" data-tamu>
        <a class="nav__masuk" href="{ke(d, 'masuk/')}" data-buka-akun="masuk">Masuk</a>
        <a class="nav__daftar" href="{ke(d, 'daftar/')}" data-buka-akun="daftar">Daftar</a>
      </div>
      <div class="profil" data-profil hidden>
        <button class="profil__inisial" type="button" aria-expanded="false" aria-controls="menu-profil" data-inisial></button>
        <div class="profil__menu" id="menu-profil" hidden>
          <p class="profil__nama" data-nama></p>
          <p class="profil__email" data-email></p>
          <a href="{ke(d, 'favorit/')}">Resep favorit</a>
          <button type="button" data-keluar>Keluar</button>
        </div>
      </div>
    </div>
  </div>
</header>

<nav class="tab" aria-label="Menu utama">{tautan_tab}</nav>

<main id="isi">
{isi}
{langganan(d) if pakai_langganan else ''}
</main>

<footer class="kaki">
  <div class="isi">
    <div class="kaki__atas">
      <div class="kaki__merek">
        <a class="logo" href="{ke(d)}">Nusantara Foodie<span>.</span></a>
        <p>Resep Indonesia untuk dapur kos. Takaran jelas, alat seadanya.</p>
      </div>
      <nav class="kaki__jelajah" aria-label="Jelajahi"><p>Jelajahi</p><ul>{kaki_jelajah}</ul></nav>
      <nav class="kaki__kategori" aria-label="Kategori resep"><p>Kategori</p><ul>{kaki_kategori}</ul></nav>
      <nav class="kaki__lainnya" aria-label="Lainnya"><p>Lainnya</p><ul>
        <li><a href="{ke(d, 'favorit/')}">Resep favorit</a></li>
        <li><a href="{ke(d, 'tentang/#foto')}">Kredit foto</a></li>
        <li><a href="#isi">Kembali ke atas</a></li>
      </ul></nav>
    </div>
    <p class="kaki__bawah">© 2026 Nusantara Foodie. Prototipe mata kuliah Interaksi Manusia dan Komputer.</p>
  </div>
</footer>
{dialog}
</body>
</html>
"""


def kepala_tengah(judul: str, ket: str, tambahan: str = "", atribut: str = "") -> str:
    return f"""<div class="kepala-halaman">
  <h1>{e(judul)}</h1>
  <p{atribut}>{e(ket)}</p>
  {tambahan}
</div>"""


# --- Beranda ----------------------------------------------------------------
def beranda() -> str:
    d = 0
    populer = ["ayam-goreng-bawang-putih", "nasi-goreng-telur", "ayam-bakar-madu", "mie-goreng"]
    # Resep di slide populer tidak diulang di dua daftar ini.
    pilihan = ["seblak", "soto-ayam", "telur-balado", "orek-tempe",
               "bakso-sapi", "ayam-kecap", "sate-ayam", "nasi-gila"]
    lain = ["sayur-bening-bayam", "bubur-ayam", "tumis-kangkung", "martabak-manis"]
    kartu_pilihan = [f"<li>{kartu(peta_resep[s], d)}</li>" for s in pilihan]
    kartu_pilihan.insert(5, f"<li>{promo(d)}</li>")
    hiasan = "aset/img/desain"
    slide = "".join(slide_populer(peta_resep[s], i, len(populer)) for i, s in enumerate(populer, 1))
    titik = "".join(f'<button class="titik" type="button" data-titik aria-label="Tampilkan {e(peta_resep[s]["judul"])}"></button>'
                    for s in populer)

    isi = f"""
<h1 class="sr-only">Nusantara Foodie, resep masakan Indonesia untuk anak kos</h1>
<section class="populer" data-populer aria-label="Resep populer">
  <ul class="populer__jalur" data-jalur-populer>{slide}</ul>
  <div class="populer__tombol">
    <button type="button" data-geser-populer="-1" aria-label="Resep sebelumnya">{ikon('kiri')}</button>
    {titik}
    <button type="button" data-geser-populer="1" aria-label="Resep berikutnya">{ikon('kanan')}</button>
  </div>
</section>

<div class="isi">
  <section class="seksi">
    <div class="judul-seksi">
      <h2>Kategori</h2>
      <a class="tombol tombol--biru" href="{ke(d, 'kategori/')}">Lihat semua kategori</a>
    </div>
    <ul class="ubin-baris">{''.join(ubin(k, d) for k in kategori[:6])}</ul>
  </section>

  <section class="seksi">
    <div class="judul-tengah">
      <h2>Resep sederhana dan lezat</h2>
      <p>Resep pilihan yang mudah dipraktikkan dengan bahan sederhana dan alat seadanya.</p>
    </div>
    <ul class="kisi">{''.join(kartu_pilihan)}</ul>
  </section>

  <section class="seksi koki">
    <div>
      <h2>Semua orang bisa menjadi koki di dapur mereka sendiri</h2>
      <p>Takaran jelas, alat seadanya, dan daftar bahan yang selalu dekat dengan langkah memasaknya.</p>
      <a class="tombol" href="{ke(d, 'blog/')}">Pelajari lebih lanjut</a>
    </div>
    <img src="{hiasan}/koki.webp" alt="Koki tersenyum sambil membawa sepiring salad" loading="lazy" width="692" height="597">
  </section>

  <section class="seksi kisah">
    <div class="kisah__teks">
      <p class="label-hitam">Tentang kami</p>
      <h2>Kisah kuliner kami</h2>
      <p>Nusantara Foodie dibuat mahasiswa Purwokerto untuk anak kos yang ingin masak sendiri, walau uang, bahan, dan alatnya terbatas.</p>
      <a class="tombol tombol--garis tombol--kecil" href="{ke(d, 'tentang/')}">Baca selengkapnya</a>
    </div>
    <img class="kisah__ayam" src="{hiasan}/kisah-ayam.webp" alt="Daging dipanggang di wajan dengan penjepit" loading="lazy" width="298" height="307">
    <img class="kisah__koki" src="{hiasan}/kisah-koki.webp" alt="Juru masak menata hidangan di dapur" loading="lazy" width="393" height="646">
    <img class="kisah__wajan" src="{hiasan}/kisah-wajan.webp" alt="Wajan berisi sayuran yang mengepul" loading="lazy" width="843" height="312">
  </section>

  <section class="seksi">
    <div class="judul-seksi"><h2>Cobalah resep lezat ini untuk membuat harimu menyenangkan</h2><a class="tombol tombol--biru" href="{ke(d, 'resep/')}">Semua resep</a></div>
    <ul class="kisi kisi--empat">{''.join(f'<li>{kartu(peta_resep[s], d, rapat=True)}</li>' for s in lain)}</ul>
  </section>
</div>"""
    return halaman(judul=f"{SITUS} | Masak enak di kosan", d=d, aktif="beranda", isi=isi, pakai_langganan=True,
                   ket="Resep masakan Indonesia untuk anak kos: takaran jelas, alat seadanya.")


# --- Resep ------------------------------------------------------------------
def teks_cari(r: dict) -> str:
    return " ".join([r["judul"], *(b["nama"] for b in r["bahan"]), *(nama_kategori[k] for k in r["kategori"])])


def halaman_resep() -> str:
    d = 1
    pil = ['<button class="pil" type="button" data-kategori="" aria-pressed="true">Semua</button>']
    pil += [f'<button class="pil" type="button" data-kategori="{k["slug"]}" aria-pressed="false">{e(k["nama"])}</button>'
            for k in kategori]
    butir = [f'<li data-resep data-kelompok="{" ".join(r["kategori"])}" data-menit="{total_menit(r)}" '
             f'data-alat="{len(r["alatMasak"])}" data-teks="{e(teks_cari(r))}">{kartu(r, d, muat=SEGERA if i < 1 else NANTI)}</li>' for i, r in enumerate(resep)]
    butir.insert(5, f"<li data-promo>{promo(d)}</li>")
    tercepat = sorted(resep, key=total_menit)[:6]
    saran = [peta_resep[s] for s in ("nasi-goreng-telur", "ayam-bakar-madu", "nasi-gila", "martabak-manis")]

    isi = f"""
<div class="isi">
  {kepala_tengah("Semua Resep", "Takaran jelas, alat seadanya. Cari nama masakan, atau bahan yang kamu punya.",
                 kolom_cari(d, "resep/", "Cari resep atau bahan", "Cari resep atau bahan"))}
  <div class="saringan" role="group" aria-label="Kategori">{''.join(pil)}</div>

  <div class="hasil">
    <div role="status"><h2 data-status>{len(resep)} resep</h2></div>
    <button class="tautan" type="button" data-hapus hidden>Hapus pencarian</button>
    <div class="hasil__saring" role="group" aria-label="Saring menurut waktu dan alat">
      <button class="pil" type="button" data-saring="cepat" aria-pressed="false">Maks 30 menit</button>
      <button class="pil" type="button" data-saring="satualat" aria-pressed="false">Cukup 1 alat masak</button>
    </div>
  </div>
  <ul class="kisi" data-daftar-resep>{''.join(butir)}</ul>
  <nav class="nomor" data-nomor aria-label="Halaman resep" hidden></nav>
  <div data-tercepat>{geser("Paling cepat dimasak", [kartu_lebar(r, d) for r in tercepat])}</div>

  <section class="kosong" data-kosong hidden>
    <span class="kosong__ikon" aria-hidden="true">?</span>
    <h2 data-judul-kosong>Tidak ada resep yang cocok</h2>
    <p>Coba kata yang lebih umum seperti nasi, ayam, atau tempe. Kamu juga bisa mulai dari resep di bawah ini.</p>
    <button class="tombol" type="button" data-hapus>Lihat semua resep</button>
    <h3>Resep yang mungkin kamu suka</h3>
    <ul class="kisi kisi--empat">{''.join(f'<li>{kartu(r, d, "h4", rapat=True)}</li>' for r in saran)}</ul>
  </section>
</div>"""
    return halaman(judul=f"Semua Resep | {SITUS}", d=d, aktif="resep", isi=isi,
                   ket=f"{len(resep)} resep Indonesia dengan takaran jelas dan alat seadanya.")


def halaman_kategori() -> str:
    d = 1
    isi = f"""
<div class="isi">
  {kepala_tengah("Semua Kategori", f"{len(kategori)} kategori, dari sarapan sampai yang pedas-pedas.")}
  <ul class="ubin-semua">{''.join(ubin(k, d) for k in kategori)}</ul>
</div>"""
    return halaman(judul=f"Semua Kategori | {SITUS}", d=d, aktif="resep", isi=isi,
                   ket="Pilih resep berdasarkan bahan utama atau jenis masakannya.")


def halaman_satu_kategori(k: dict) -> str:
    d = 2
    isinya = [r for r in resep if k["slug"] in r["kategori"]]
    isi = f"""
<div class="isi">
  {remah(d, ("Beranda", ""), ("Kategori", "kategori/"), akhir=k['nama'])}
  {kepala_tengah(k['nama'], f"{len(isinya)} resep dalam kategori ini.")}
  <ul class="kisi">{''.join(f'<li>{kartu(r, d, "h2", muat=SEGERA if i < 1 else NANTI)}</li>' for i, r in enumerate(isinya))}</ul>
  <p class="tengah"><a class="tombol tombol--garis" href="{ke(d, 'kategori/')}">Lihat kategori lain</a></p>
</div>"""
    return halaman(judul=f"Resep {k['nama']} | {SITUS}", d=d, aktif="resep", isi=isi,
                   ket=f"Kumpulan resep {k['nama'].lower()} dengan takaran jelas dan alat seadanya.")


def halaman_detail(r: dict) -> str:
    d = 2
    mirip = sorted((x for x in resep if x is not r),
                   key=lambda x: -len(set(x["kategori"]) & set(r["kategori"])))[:4]

    bahan = ""
    for b in r["bahan"]:
        opsional = " <em>opsional</em>" if b.get("opsional") else ""
        ganti = f"<small>Bisa diganti {e(b['pengganti'])}.</small>" if b.get("pengganti") else ""
        bahan += (f'<li><label><input type="checkbox" value="{e(b["id"])}">'
                  f'<span><b>{e(b["jumlah"])}</b> {e(b["nama"])}{opsional}{ganti}</span></label></li>')

    langkah = "".join(f'<li id="langkah-{i}"><h3>{e(l["judul"])}</h3><p>{e(l["isi"])}</p></li>'
                      for i, l in enumerate(r["langkah"], 1))
    sumber = " · ".join(f'<a href="{e(s["url"])}" rel="noopener">{e(s["nama"])}</a>' if s.get("url") else e(s["nama"])
                        for s in r["sumber"])
    tunggu = f'<li>{ikon("jam")}<span>Menunggu<b>{waktu(r["tunggu"])}</b></span></li>' if r.get("tunggu") else ""

    isi = f"""
<div class="isi">
  {remah(d, ("Beranda", ""), ("Resep", "resep/"), akhir=r['judul'])}
  <div class="detail-kepala">
    <h1>{e(r['judul'])}</h1>
    <div class="detail-info">
      {penulis('12 Desember 2026')}
      <ul>
        <li>{ikon('jam')}<span>Memasak<b>{waktu(r['menit'])}</b></span></li>
        {tunggu}
        <li>{ikon('garpu')}<span>Porsi<b>{e(r['porsi'])}</b></span></li>
        <li>{ikon('wajan')}<span>Alat masak<b>{e(' + '.join(r['alatMasak']))}</b></span></li>
      </ul>
    </div>
    <div class="detail-aksi">
      <button type="button" data-hati="{r['slug']}" data-judul="{e(r['judul'])}" aria-pressed="false"><span>{ikon('hati')}</span><b data-teks-hati>Simpan</b></button>
      <button type="button" data-cetak><span>{ikon('cetak')}</span><b>Cetak</b></button>
      <button type="button" data-bagikan><span>{ikon('bagikan')}</span><b>Bagikan</b></button>
    </div>
  </div>

  <div class="detail">
    <div class="detail__foto">
      {foto(r['slug'], r['alt'], d, '(min-width: 1000px) 840px, (min-width: 621px) 90vw, 340px', 'fetchpriority="high"')}
      <p>{e(r['ringkasan'])}</p>
      <p class="detail__alat"><b>Alat yang dipakai:</b> {e(', '.join(x.lower() for x in r['alatMasak'] + r['alatLain']))}.</p>
    </div>

    <aside class="detail__sisi">
      <div class="panel-bahan">
        <h2>Bahan-bahan</h2>
        <p>Untuk {e(r['porsi'])}. 1 sdm = 15 ml, 1 sdt = 5 ml.</p>
        <ul class="bahan" data-bahan="{r['slug']}">{bahan}</ul>
      </div>
    </aside>

    <div class="detail__langkah" data-langkah>
      <h2>Cara memasak</h2>
      <ol class="langkah">{langkah}</ol>
      <h2>Saran penyajian</h2>
      <ul class="saran">{''.join(f'<li>{e(s)}</li>' for s in r['saran'])}</ul>
      <p class="sumber">Sumber: {sumber}</p>
    </div>
  </div>

  <section class="seksi">
    <div class="judul-seksi"><h2>Resep lainnya</h2><a class="tombol tombol--biru" href="{ke(d, 'resep/')}">Semua resep</a></div>
    <ul class="kisi kisi--empat">{''.join(f'<li>{kartu(x, d, rapat=True)}</li>' for x in mirip)}</ul>
  </section>
</div>

<div class="bar-bahan" data-bar-bahan hidden><button class="tombol" type="button" data-buka-bahan>Lihat bahan</button></div>
<dialog class="lembar" data-lembar aria-label="Bahan-bahan">
  <div class="lembar__kepala"><p>Bahan-bahan</p><button type="button" data-tutup aria-label="Tutup">{ikon('tutup')}</button></div>
  <div data-isi-lembar></div>
</dialog>"""
    return halaman(judul=f"{r['judul']} | {SITUS}", d=d, aktif="resep", isi=isi, ket=r["ringkasan"])


# --- Favorit ----------------------------------------------------------------
def halaman_favorit() -> str:
    d = 1
    # Semua kartu sudah ada di halaman. JavaScript hanya menampilkan yang disimpan.
    butir = "".join(f'<li data-slug="{r["slug"]}" data-menit="{total_menit(r)}" data-nama="{e(r["judul"])}" hidden>'
                    f'{kartu(r, d, "h2")}</li>' for r in resep)
    saran = [peta_resep[s] for s in ("nasi-goreng-telur", "orek-tempe", "sayur-bening-bayam", "ayam-bakar-madu")]
    isi = f"""
<div class="isi" data-favorit>
  {kepala_tengah("Resep Favorit", "Belum ada resep tersimpan", atribut=' role="status" data-ringkas')}
  <div class="urut" data-urut hidden>
    <label class="sr-only" for="urut">Urutkan</label>
    <select id="urut"><option value="baru">Terbaru disimpan</option><option value="cepat">Paling cepat dimasak</option><option value="nama">Nama A–Z</option></select>
  </div>
  <ul class="kisi" data-kisi>{butir}</ul>
  <section class="kosong" data-favorit-kosong>
    <span class="kosong__ikon kosong__ikon--hati">{ikon('hati')}</span>
    <h2>Simpan resep pertamamu</h2>
    <p>Tekan ikon hati pada kartu resep untuk menyimpannya di sini. Daftarnya tersimpan di perangkat ini, tanpa perlu akun.</p>
    <a class="tombol" href="{ke(d, 'resep/')}">Jelajahi resep</a>
    <h3>Coba mulai dari sini</h3>
    <ul class="kisi kisi--empat">{''.join(f'<li>{kartu(r, d, "h4", rapat=True)}</li>' for r in saran)}</ul>
  </section>
</div>"""
    return halaman(judul=f"Resep Favorit | {SITUS}", d=d, aktif="favorit", isi=isi,
                   ket="Resep yang kamu simpan di perangkat ini.")


# --- Blog -------------------------------------------------------------------
def kartu_blog(p: dict, d: int, gelap: bool = False, muat: str = NANTI) -> str:
    return f"""<article class="kartu-blog{' kartu-blog--gelap' if gelap else ''}">
  {foto(p['foto'], p['alt'], d, muat=muat)}
  <div class="kartu-blog__isi">
    <h3>{e(p['judul'])}</h3>
    <p>{e(p['ringkasan'])}</p>
    <div class="kartu-blog__kaki"><span>{lama_baca(p)} · {tanggal(p['tanggal'])}</span>
      <a class="tombol tombol--garis tombol--kecil" href="{ke(d, f"blog/{p['slug']}/")}" aria-label="Baca {e(p['judul'])}">Baca</a></div>
  </div>
</article>"""


def halaman_blog() -> str:
    d = 1
    bagian = ""
    for kunci, judul, gelap in (("dasar", "Menguasai dasar-dasarnya", False),
                                ("selera", "Memuaskan selera setiap orang", True),
                                ("tips", "Tips & trik", False)):
        butir = ""
        for p in blog:
            if p["bagian"] == kunci:
                teks = " ".join([p["judul"], p["ringkasan"], *(b["isi"] for b in p["isi"])])
                butir += f'<li data-artikel data-teks="{e(teks)}">{kartu_blog(p, d, gelap, SEGERA if p is blog[0] else NANTI)}</li>'
        bagian += f'<section class="blog-bagian" data-bagian><h2>{e(judul)}</h2><ul class="kisi">{butir}</ul></section>'
    isi = f"""
<div class="isi" data-blog>
  {kepala_tengah("Blog & Artikel", "Tips memasak harian, cara memilih alat, dan trik dapur untuk anak kos.",
                 kolom_cari(d, "blog/", "Cari artikel", "Cari artikel"))}
  <p class="blog-status" role="status" data-status-blog></p>
  {bagian}
  <section class="kosong" data-kosong-blog hidden>
    <span class="kosong__ikon" aria-hidden="true">?</span>
    <h2>Tidak ada artikel yang cocok</h2>
    <p>Coba kata lain seperti bumbu, pedas, atau wajan.</p>
    <button class="tombol" type="button" data-hapus-blog>Lihat semua artikel</button>
  </section>
</div>"""
    return halaman(judul=f"Blog & Artikel | {SITUS}", d=d, aktif="blog", isi=isi,
                   ket="Tips memasak dan trik dapur untuk anak kos.")


def halaman_artikel(p: dict) -> str:
    d = 2
    isi_artikel = "".join(f'<h2>{e(b["isi"])}</h2>' if b["t"] == "h2" else f'<p>{e(b["isi"])}</p>' for b in p["isi"])
    lain = sorted((x for x in blog if x is not p), key=lambda x: x["bagian"] != p["bagian"])[:3]
    isi = f"""
<div class="isi">
  {remah(d, ("Beranda", ""), ("Blog", "blog/"), akhir=p['judul'])}
  <article class="artikel">
    <header>
      <h1>{e(p['judul'])}</h1>
      {penulis(f"{tanggal(p['tanggal'])} · {lama_baca(p)}")}
      <p class="artikel__ringkas">{e(p['ringkasan'])}</p>
    </header>
    {foto(p['foto'], p['alt'], d, '(min-width: 1000px) 1000px, (min-width: 621px) 90vw, 340px', 'fetchpriority="high"')}
    <div class="artikel__badan">
      <div class="artikel__isi">{isi_artikel}</div>
      <div class="artikel__bagikan"><p>Bagikan artikel ini</p><button class="tombol tombol--garis tombol--kecil" type="button" data-bagikan>{ikon('bagikan')}<b>Bagikan</b></button></div>
    </div>
  </article>
  <section class="seksi">
    <div class="judul-seksi"><h2>Artikel lainnya</h2><a class="tombol tombol--biru" href="{ke(d, 'blog/')}">Semua artikel</a></div>
    <ul class="kisi">{''.join(f'<li>{kartu_blog(x, d)}</li>' for x in lain)}</ul>
  </section>
</div>"""
    return halaman(judul=f"{p['judul']} | {SITUS}", d=d, aktif="blog", isi=isi, ket=p["ringkasan"])


# --- Tentang ----------------------------------------------------------------
def halaman_tentang() -> str:
    d = 1
    nama_foto = {"penjual-sayur": "Pedagang sayur", "sayur-pasar": "Sayur di pasar", "rempah": "Rempah"}
    baris = ""
    for s, k in kredit.items():
        nama = peta_resep[s]["judul"] if s in peta_resep else nama_foto[s]
        baris += (f'<li><span>{e(nama)}</span><span><a href="{e(k["url"])}" rel="noopener">{e(k["pembuat"])}</a>, '
                  f'<a href="{e(k["lisensiUrl"])}" rel="noopener">{e(k["lisensi"])}</a></span></li>')
    keterangan = ["Menumis di wajan", "Menuang bumbu ke wajan", "Sayuran yang sudah dipotong dadu", "Memotret sup dengan ponsel"]
    alasan = [("Takaran yang jelas", "Hampir semua bahan punya takaran, dalam gram, sendok, atau jumlah buah. Tidak perlu menebak."),
              ("Alat ditulis dari awal", "Kamu tahu butuh wajan, panci, atau teflon sebelum mulai. Ada juga saringan untuk resep yang cukup satu alat."),
              ("Bahan dekat dengan langkah", "Daftar bahan selalu bisa dilihat tanpa kehilangan posisi, walau tangan sudah kotor.")]
    dapur = "".join(f'<li><img src="{berkas(d, f"aset/img/desain/dapur-{i}.webp")}" alt="{e(t)}" loading="lazy" width="296" height="228"></li>'
                    for i, t in enumerate(keterangan, 1))
    unggulan = [peta_resep[s] for s in ("ayam-bakar-madu", "martabak-manis", "rawon-sapi", "soto-ayam")]
    isi = f"""
<div class="isi">
  <div class="sambutan">
    <h1>Selamat datang di surga kuliner kami!</h1>
    <div>
      <p>Saya Bagus Maulana. Nusantara Foodie saya buat untuk anak kos dan siapa pun yang baru mulai memasak: resep Indonesia dengan takaran jelas dan alat seadanya.</p>
      <a class="tombol" href="{ke(d, 'resep/')}">Jelajahi resep</a>
    </div>
  </div>

  <section class="cerita">
    <div class="cerita__atas">
      {foto('penjual-sayur', 'Pedagang sayur di pasar tradisional', d, '(min-width: 1000px) 610px, (min-width: 621px) 90vw, 340px')}
      <div>
        <h2>Dari Purwokerto untuk dapur kosmu</h2>
        <p>Memasak sambil membuka ponsel sering merepotkan: takarannya tidak jelas, alatnya baru disebut di tengah langkah, dan daftar bahannya jauh di atas. Situs ini dibuat untuk membereskan tiga hal itu.</p>
        <p>Setiap resep mencantumkan sumbernya di bagian bawah halaman.</p>
        <p>Nusantara Foodie adalah prototipe untuk mata kuliah Interaksi Manusia dan Komputer, Teknik Informatika, Universitas Muhammadiyah Purwokerto.</p>
        <p>Salam hangat,<br><strong>Bagus Maulana</strong></p>
      </div>
    </div>
  </section>

  <section class="seksi alasan">
    <h2>Yang kami utamakan di setiap resep</h2>
    <ul>{''.join(f'<li><h3>{e(j)}</h3><p>{e(t)}</p></li>' for j, t in alasan)}</ul>
  </section>

  <ul class="dapur">{dapur}</ul>

  {geser("Resep unggulan", [kartu_lebar(r, d) for r in unggulan])}

  <section class="seksi" id="foto">
    <div class="judul-seksi"><h2>Kredit foto</h2></div>
    <p>Foto resep berasal dari Wikimedia Commons dan dipotong ke rasio 4:3. Fotonya ilustrasi, jadi hasil masakanmu bisa berbeda. Ikon kategori, foto dapur, dan gambar hiasan berasal dari file desain Figma kami.</p>
    <details class="kredit"><summary>Lihat {len(kredit)} foto dan lisensinya</summary><ul>{baris}</ul></details>
  </section>
</div>"""
    return halaman(judul=f"Tentang kami | {SITUS}", d=d, aktif="tentang", isi=isi,
                   ket="Kenapa Nusantara Foodie dibuat dan untuk siapa.")


# --- Akun dan 404 -----------------------------------------------------------
def halaman_akun(mode: str) -> str:
    judul = "Buat akun" if mode == "daftar" else "Masuk"
    return halaman(judul=f"{judul} | {SITUS}", d=1, aktif="masuk",
                   isi=f'<div class="isi halaman-akun">{panel_akun(1, mode, False)}</div>',
                   ket=f"{judul} ke Nusantara Foodie.")


def halaman_404() -> str:
    isi = f"""<div class="isi"><section class="kosong">
  <span class="kosong__ikon" aria-hidden="true">?</span>
  <h1>Halaman tidak ditemukan</h1>
  <p>Alamatnya mungkin salah ketik atau sudah dipindah.</p>
  <a class="tombol" href="{ke(0, 'resep/')}">Cari resep</a>
</section></div>"""
    hasil = halaman(judul=f"Halaman tidak ditemukan | {SITUS}", d=0, aktif="", isi=isi,
                    ket="Halaman yang kamu cari tidak ada.")
    # GitHub Pages menampilkan 404.html di alamat mana pun, jadi semua tautan
    # di halaman ini dihitung dari akar situs lewat <base>.
    return (hasil.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/nusantara-foodie/">', 1)
                 .replace('href="#isi"', 'href="404.html#isi"'))


# --- Tulis semua halaman ----------------------------------------------------
def periksa() -> None:
    """Hentikan build kalau data resep tidak lengkap."""
    for r in resep:
        assert r["bahan"] and r["langkah"] and r["alatMasak"] and r["sumber"], f"{r['slug']}: data belum lengkap"
        assert all(k in nama_kategori for k in r["kategori"]), f"{r['slug']}: kategori tidak dikenal"
        for akhiran in ("", "-kecil"):
            assert (AKAR / f"aset/img/{r['slug']}{akhiran}.webp").exists(), f"{r['slug']}{akhiran}: foto tidak ada"


if __name__ == "__main__":
    periksa()
    semua = {"index.html": beranda(), "404.html": halaman_404(), "resep/index.html": halaman_resep(),
             "kategori/index.html": halaman_kategori(), "favorit/index.html": halaman_favorit(),
             "blog/index.html": halaman_blog(), "tentang/index.html": halaman_tentang(),
             "masuk/index.html": halaman_akun("masuk"), "daftar/index.html": halaman_akun("daftar")}
    semua |= {f"resep/{r['slug']}/index.html": halaman_detail(r) for r in resep}
    semua |= {f"kategori/{k['slug']}/index.html": halaman_satu_kategori(k) for k in kategori}
    semua |= {f"blog/{p['slug']}/index.html": halaman_artikel(p) for p in blog}

    # Folder ini hanya berisi hasil build, jadi aman dikosongkan dulu supaya
    # halaman yang datanya sudah dihapus tidak tertinggal.
    for folder in ("resep", "kategori", "blog"):
        shutil.rmtree(AKAR / folder, ignore_errors=True)
    for jalur, isi_halaman in semua.items():
        tujuan = AKAR / jalur
        tujuan.parent.mkdir(parents=True, exist_ok=True)
        tujuan.write_text(isi_halaman, encoding="utf-8", newline="\n")
    print(f"Selesai: {len(semua)} halaman.")
