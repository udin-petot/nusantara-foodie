#!/usr/bin/env python3
"""Pembangun situs statis Nusantara Foodie.

Menjalankan: python build.py
Hasil: HTML siap saji di folder ini. Tidak butuh Node, tidak butuh build step
untuk dibuka — cukup buka index.html atau taruh seluruh folder di GitHub Pages.

Data ada di ./data, gambar di ./aset/img.
"""
from __future__ import annotations

import html
import json
import shutil
from datetime import date
from pathlib import Path

AKAR = Path(__file__).parent
DATA = AKAR / "data"

resep = json.loads((DATA / "resep.json").read_text(encoding="utf-8"))
kategori = json.loads((DATA / "kategori.json").read_text(encoding="utf-8"))
blog = json.loads((DATA / "blog.json").read_text(encoding="utf-8"))
kredit = json.loads((DATA / "kredit.json").read_text(encoding="utf-8"))

peta_resep = {r["slug"]: r for r in resep}
peta_kategori = {k["slug"]: k for k in kategori}

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

SITUS = "Nusantara Foodie"


# --- Alat bantu -------------------------------------------------------------
def e(teks) -> str:
    return html.escape(str(teks), quote=False)


def a(teks) -> str:
    return html.escape(str(teks), quote=True)


def P(dalam: int, jalur: str) -> str:
    """Jalur relatif terhadap kedalaman halaman."""
    awalan = "../" * dalam if dalam else "./"
    return awalan + jalur


def url_hal(dalam: int, jalur: str) -> str:
    """Tautan halaman. Selalu menunjuk index.html supaya situs juga jalan
    kalau dibuka langsung dari folder (file://), bukan cuma lewat server."""
    awalan = "../" * dalam if dalam else ""
    dasar, _, frag = jalur.partition("#")
    if dasar == "" or dasar.endswith("/"):
        dasar = dasar + "index.html"
    return awalan + dasar + (("#" + frag) if frag else "")


def menit_teks(r: dict) -> str:
    total = int(r["menit"]) + int(r.get("tunggu") or 0)
    if total < 60:
        return f"{total} menit"
    jam, sisa = divmod(total, 60)
    if sisa == 0:
        return f"{jam} jam"
    return f"{jam} jam {sisa} menit"


def menit_saja(r: dict) -> str:
    return f'{int(r["menit"])} menit'


def tanggal_id(iso: str) -> str:
    t = date.fromisoformat(iso)
    return f"{t.day} {BULAN[t.month - 1]} {t.year}"


def nama_kategori(r: dict) -> str:
    return peta_kategori[r["kategori"][0]]["nama"]


def teks_cari(r: dict) -> str:
    bagian = [r["judul"], r["ringkasan"]]
    bagian += [b["nama"] for b in r["bahan"]]
    bagian += [peta_kategori[k]["nama"] for k in r["kategori"]]
    return " ".join(bagian)


# --- Ikon -------------------------------------------------------------------
IKON = {
    "jam": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "garpu": '<path d="M8 3v6a2 2 0 0 0 4 0V3"/><path d="M10 9v12"/><path d="M17 21V3"/><path d="M17 3c1.8 1.4 2.4 3.2 2.4 5.2S18.8 12 17 12"/>',
    "wajan": '<path d="M3 10h12a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6z"/><path d="M15 10l6-3"/>',
    "panci": '<path d="M4 9h16v6a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M2 9h20"/><path d="M8 9V6"/><path d="M16 9V6"/>',
    "hati": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21.2l7.8-7.7 1.1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    "panah": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "panah-kiri": '<path d="M19 12H5"/><path d="m11 18-6-6 6-6"/>',
    "cari": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/>',
    "menu": '<path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/>',
    "tutup": '<path d="M6 6l12 12"/><path d="M18 6 6 18"/>',
    "cetak": '<path d="M7 8V3h10v5"/><rect x="4" y="8" width="16" height="8" rx="2"/><path d="M7 16h10v5H7z"/>',
    "bagikan": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 10.7 6.8-4.4"/><path d="m8.6 13.3 6.8 4.4"/>',
    "surel": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.6 6.4h.01"/>',
    "buku": '<path d="M4 5a2 2 0 0 1 2-2h13v18H6a2 2 0 0 1-2-2z"/><path d="M8 3v18"/>',
}


def ikon(nama: str, kelas: str = "") -> str:
    k = f' class="{kelas}"' if kelas else ""
    return (f'<svg{k} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IKON[nama]}</svg>')


# --- Komponen ---------------------------------------------------------------
def kartu(r: dict, dalam: int, rapat: bool = False, atribut: str = "", tingkat: str = "h3") -> str:
    kelas = "kartu kartu--rapat" if rapat else "kartu"
    kecil = P(dalam, f"aset/img/{r['slug']}-kecil.webp")
    besar = P(dalam, f"aset/img/{r['slug']}.webp")
    return f"""<article class="{kelas}"{atribut}>
  <div class="kartu__foto">
    <img src="{a(kecil)}" srcset="{a(kecil)} 600w, {a(besar)} 1200w" sizes="(min-width: 1024px) 400px, (min-width: 640px) 50vw, 100vw" alt="{a(r['alt'])}" loading="lazy" decoding="async" width="600" height="450">
    <button class="hati" type="button" data-hati="{a(r['slug'])}" data-label="{a(r['judul'])}" aria-pressed="false" aria-label="Simpan {a(r['judul'])} ke favorit">{ikon('hati')}</button>
  </div>
  <{tingkat} class="kartu__judul"><a href="{a(url_hal(dalam, f"resep/{r['slug']}/"))}">{e(r['judul'])}</a></{tingkat}>
  <ul class="kartu__meta">
    <li>{ikon('jam')}{menit_saja(r)}</li>
    <li>{ikon('garpu')}{e(nama_kategori(r))}</li>
  </ul>
</article>"""


def kartu_promo(dalam: int) -> str:
    return f"""<a class="kartu-promo" href="{a(url_hal(dalam, 'kategori/sayur/'))}">
  <div>
    <p class="kartu-promo__label">Catatan dapur</p>
    <p class="kartu-promo__judul">Jangan lupa makan makanan sehat</p>
  </div>
  <span class="kartu-promo__panah">{ikon('panah')}</span>
  <span class="kartu-promo__foto" aria-hidden="true"><img src="{a(P(dalam, 'aset/img/tumis-kangkung-kecil.webp'))}" alt="" loading="lazy" width="190" height="190"></span>
</a>"""


def ubin_kategori(k: dict, dalam: int, besar: bool = False) -> str:
    kelas = "kategori-besar" if besar else "kategori"
    bulat = "kategori-besar__bulat" if besar else "kategori__bulat"
    return f"""<a class="{kelas}" href="{a(url_hal(dalam, f"kategori/{k['slug']}/"))}" style="--tint:{k['tint']}">
  <span class="{bulat}"><img src="{a(P(dalam, f"aset/img/{k['foto']}-kecil.webp"))}" alt="" loading="lazy" width="120" height="120"></span>
  <span>
    <span class="{'kategori-besar__nama' if besar else 'kategori__nama'}">{e(k['nama'])}</span>
    <span class="{'kategori-besar__jumlah' if besar else 'kategori__jumlah'}">{k['jumlah']} resep</span>
  </span>
</a>"""


def judul_seksi(judul: str, dalam: int, tautan: str | None = None, teks_tautan: str = "", ket: str = "") -> str:
    if ket:
        return f"""<div class="judul-seksi judul-seksi--tengah">
  <h2>{e(judul)}</h2>
  <p>{e(ket)}</p>
  {f'<a class="judul-seksi__tautan" href="{a(tautan)}">{e(teks_tautan)}{ikon("panah", "ikon-panah")}</a>' if tautan else ""}
</div>"""
    kanan = (f'<a class="judul-seksi__tautan" href="{a(tautan)}">{e(teks_tautan)}</a>'
             if tautan else "")
    return f"""<div class="judul-seksi">
  <h2>{e(judul)}</h2>
  {kanan}
</div>"""


SEAL = """<span class="seal" aria-hidden="true">
<svg viewBox="0 0 150 150" role="presentation">
  <circle cx="75" cy="75" r="75" fill="#000"/>
  <g stroke="#fff" stroke-width="1.4" stroke-linecap="round">{tanda}</g>
  <path id="jalur-seal" d="M75,75 m-55,0 a55,55 0 1,1 110,0 a55,55 0 1,1 -110,0" fill="none"/>
  <g class="seal__putar">
    <text fill="#fff" font-family="Inter, sans-serif" font-size="10.5" font-weight="600" letter-spacing="2.4">
      <textPath href="#jalur-seal" startOffset="0">HAND-PICKED RECIPES · HAND-PICKED RECIPES ·</textPath>
    </text>
  </g>
  <circle cx="75" cy="75" r="33" fill="#fff"/>
  <path d="M66 77l5 5 12-12" fill="none" stroke="#000" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
</span>""".replace("{tanda}", "".join(
    f'<line x1="75" y1="5" x2="75" y2="11" transform="rotate({i * 15} 75 75)"/>' for i in range(24)
))


# --- Kerangka ---------------------------------------------------------------
def halaman(*, judul: str, ket: str, dalam: int, aktif: str, isi: str,
            skrip: str = "", kelas_body: str = "") -> str:
    navigasi = [("Beranda", url_hal(dalam, ""), "beranda"),
                ("Resep", url_hal(dalam, "resep/"), "resep"),
                ("Blog", url_hal(dalam, "blog/"), "blog"),
                ("Tentang", url_hal(dalam, "tentang/"), "tentang")]

    def menu(kelas: str) -> str:
        baris = []
        for nama, url, kunci in navigasi:
            sekarang = ' aria-current="page"' if kunci == aktif else ""
            baris.append(f'<a href="{a(url)}"{sekarang}>{e(nama)}</a>')
        if kelas == "ponsel":
            masuk = ' aria-current="page"' if aktif == "masuk" else ""
            fav_aktif = ' aria-current="page"' if aktif == "favorit" else ""
            baris.append(f'<a href="{a(url_hal(dalam, "masuk/"))}"{masuk}>Masuk</a>')
            baris.append(f'<a href="{a(url_hal(dalam, "favorit/"))}"{fav_aktif}>Favorit</a>')
        return "".join(baris)

    fav = url_hal(dalam, "favorit/")
    css = P(dalam, "aset/css/gaya.css")
    font = P(dalam, "aset/css/font.css")
    js = P(dalam, "aset/js/aplikasi.js")
    ikon_situs = P(dalam, "aset/ikon.svg")

    if aktif == "masuk":
        aksi_url, aksi_teks = url_hal(dalam, "daftar/"), "Daftar"
    else:
        aksi_url, aksi_teks = url_hal(dalam, "masuk/"), "Masuk"

    return f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(judul)}</title>
<meta name="description" content="{a(ket)}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{a(SITUS)}">
<meta property="og:title" content="{a(judul)}">
<meta property="og:description" content="{a(ket)}">
<meta property="og:locale" content="id_ID">
<link rel="icon" href="{a(ikon_situs)}" type="image/svg+xml">
<link rel="preload" href="{a(P(dalam, 'aset/font/inter-var.woff2'))}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a(font)}">
<link rel="stylesheet" href="{a(css)}">
</head>
<body class="{kelas_body}">
<a class="lewati" href="#isi">Langsung ke isi</a>

<header class="kepala">
  <div class="isi">
    <div class="nav">
      <a class="logo" href="{a(url_hal(dalam, ''))}">Nusantara Foodie<span>.</span></a>
      <nav class="nav__tautan" aria-label="Menu utama">{menu("desktop")}</nav>
      <div class="nav__aksi">
        <a class="nav__hati" href="{a(fav)}" data-ada="false" aria-label="Resep favorit">
          {ikon('hati')}<span class="nav__hitung" data-hitung-favorit></span>
        </a>
        <a class="tombol nav__masuk" href="{a(aksi_url)}">{e(aksi_teks)}</a>
        <button class="nav__buka" type="button" data-buka-menu aria-expanded="false" aria-controls="menu-hp" aria-label="Buka menu">{ikon('menu')}</button>
      </div>
    </div>
    <nav id="menu-hp" class="nav__hp" data-menu-hp data-buka="false" aria-label="Menu ponsel">{menu("ponsel")}</nav>
  </div>
</header>

<main id="isi">
{isi}
</main>

<footer class="kaki">
  <div class="isi">
    <div class="kaki__atas">
      <a class="logo" href="{a(url_hal(dalam, ''))}">Nusantara Foodie<span>.</span></a>
      <nav class="kaki__tautan" aria-label="Menu kaki">
        {menu("kaki")}
        <a href="{a(fav)}">Favorit</a>
      </nav>
      <div class="kaki__sosial">
        <a href="{a(url_hal(dalam, 'tentang/#kontak'))}" aria-label="Hubungi kami">{ikon('surel')}</a>
        <a href="{a(url_hal(dalam, 'blog/'))}" aria-label="Blog">{ikon('buku')}</a>
      </div>
    </div>
    <div class="kaki__bawah">
      <p>© <span data-tahun>2026</span> Nusantara Foodie. Prototipe tugas Interaksi Manusia dan Komputer.</p>
      <p>Foto dari Wikimedia Commons — <a class="tautan" href="{a(url_hal(dalam, 'tentang/#foto'))}">kredit</a></p>
    </div>
  </div>
</footer>

<script src="{a(js)}" defer></script>{skrip}
</body>
</html>
"""


# --- Halaman: beranda -------------------------------------------------------
def beranda() -> str:
    d = 0
    unggulan = peta_resep["ayam-goreng-bawang-putih"]
    grid = [peta_resep[s] for s in (
        "nasi-goreng-telur", "soto-ayam", "telur-balado", "mie-goreng",
        "orek-tempe", "sate-ayam", "sayur-bening-bayam", "bakso-sapi")]
    lain = [peta_resep[s] for s in (
        "tumis-kangkung", "seblak", "ayam-kecap", "tempe-mendoan",
        "bubur-ayam", "rawon-sapi", "tahu-telur", "nasi-gila")]

    isi = f"""
<div class="isi">
  <section class="hero" aria-labelledby="judul-unggulan">
    <div class="hero__teks">
      <a class="hero__label" href="{a(url_hal(d, 'resep/'))}">
        <img src="{a(P(d, 'aset/img/ayam-goreng-bawang-putih-kecil.webp'))}" alt="" width="30" height="30">
        Resep populer
      </a>
      <h1 id="judul-unggulan">{e(unggulan['judul'])}</h1>
      <p class="hero__ringkas">{e(unggulan['ringkasan'])}</p>
      <ul class="hero__meta">
        <li class="meta-pil">{ikon('jam')}{menit_teks(unggulan)}</li>
        <li class="meta-pil">{ikon('garpu')}{e(nama_kategori(unggulan))}</li>
        <li class="meta-pil">{ikon('wajan')}{e(' + '.join(unggulan['alatMasak']))}</li>
      </ul>
      <div class="hero__kaki">
        <div class="penulis">
          <p class="penulis__nama">Bagus Maulana</p>
          <p class="penulis__tanggal">12 Desember 2026</p>
        </div>
        <a class="tombol tombol--panah" href="{a(url_hal(d, f"resep/{unggulan['slug']}/"))}">
          Lihat resep<span class="tombol__bulat">{ikon('panah')}</span>
        </a>
      </div>
    </div>
    <div class="hero__foto">
      <img src="{a(P(d, 'aset/img/ayam-goreng-bawang-putih.webp'))}" alt="{a(unggulan['alt'])}" width="660" height="640" fetchpriority="high">
    </div>
    {SEAL}
  </section>

  <section class="seksi" aria-label="Kategori">
    {judul_seksi("Kategori", d, url_hal(d, "kategori/"), "Lihat semua kategori")}
    <div class="kategori-baris">
      {"".join(ubin_kategori(k, d) for k in kategori[:6])}
    </div>
  </section>

  <section class="seksi" aria-label="Resep sederhana dan lezat">
    {judul_seksi("Resep sederhana dan lezat", d,
                 ket="Kumpulan resep pilihan yang mudah dipraktikkan dengan bahan sederhana dan alat seadanya.")}
    <div class="grid-resep">
      {"".join(kartu(r, d) for r in grid)}
      {kartu_promo(d)}
    </div>
  </section>

  <section class="seksi">
    <div class="dua-kolom">
      <div class="dua-kolom__teks">
        <h2>Semua orang bisa menjadi koki di dapur mereka sendiri</h2>
        <p>Kami menulis setiap resep dengan takaran yang jelas, alat yang benar-benar ada di kosan, dan langkah yang bisa diikuti sambil tangan masih basah.</p>
        <a class="tombol tombol--garis" href="{a(url_hal(d, 'tentang/'))}">Pelajari lebih lanjut</a>
      </div>
      <div class="dua-kolom__foto">
        <img src="{a(P(d, 'aset/img/rempah.webp'))}" alt="Aneka rempah dan bumbu dapur di atas meja" loading="lazy" width="710" height="597">
      </div>
    </div>
  </section>

  <section class="seksi">
    <div class="kisah">
      <img src="{a(P(d, 'aset/img/penjual-sayur.webp'))}" alt="Pedagang sayur di pasar tradisional" loading="lazy" width="1280" height="640">
      <div class="kisah__teks">
        <p class="mata-kecil">Tentang kami</p>
        <h2>Kisah kuliner kami</h2>
        <p>Berawal dari dapur kos berukuran dua meter persegi dan resep-resep keluarga yang ditulis di buku tulis.</p>
        <a class="tombol tombol--garis tombol--kecil" href="{a(url_hal(d, 'tentang/'))}">Baca selengkapnya</a>
      </div>
    </div>
  </section>

  <section class="seksi" aria-label="Resep lainnya">
    {judul_seksi("Cobalah resep lezat ini untuk membuat harimu menyenangkan", d, url_hal(d, "resep/"), "Semua resep")}
    <div class="grid-rapat">
      {"".join(kartu(r, d, rapat=True) for r in lain)}
    </div>
  </section>

  <section class="seksi">
    <div class="langganan">
      <span class="langganan__bulat langganan__bulat--kiri" aria-hidden="true"><img src="{a(P(d, 'aset/img/martabak-manis-kecil.webp'))}" alt="" loading="lazy" width="210" height="210"></span>
      <span class="langganan__bulat langganan__bulat--kanan" aria-hidden="true"><img src="{a(P(d, 'aset/img/sate-ayam-kecil.webp'))}" alt="" loading="lazy" width="210" height="210"></span>
      <h2>Kelezatan langsung di email Anda</h2>
      <p>Dapatkan inspirasi resep terbaru, tips memasak mingguan, dan trik dapur hemat yang dikirim setiap Jumat.</p>
      <form data-langganan>
        <label class="sr-only" for="surel-langganan">Alamat email</label>
        <input id="surel-langganan" type="email" name="surel" placeholder="Alamat email Anda..." required>
        <button class="tombol" type="submit">Berlangganan</button>
      </form>
      <p class="langganan__kabar" data-kabar-langganan role="status"></p>
    </div>
  </section>
</div>
"""
    return halaman(judul="Nusantara Foodie — masak enak di kosan",
                   ket="Resep masakan Indonesia dengan takaran jelas dan alat seadang apa adanya. Dibuat untuk anak kos.",
                   dalam=d, aktif="beranda", isi=isi)


# --- Halaman: daftar resep --------------------------------------------------
def halaman_resep() -> str:
    d = 1
    chips = ['<a class="saring" href="#" data-chip="semua" data-nilai="" aria-pressed="true">Semua</a>']
    for k in kategori:
        chips.append(f'<a class="saring" href="{a(url_hal(d, f"kategori/{k['slug']}/"))}" '
                     f'data-chip="kategori" data-nilai="{a(k['slug'])}" aria-pressed="false">{e(k['nama'])}</a>')
    chips.append('<a class="saring" href="#" data-chip="cepat" data-nilai="" aria-pressed="false">Maks 30 menit</a>')
    chips.append('<a class="saring" href="#" data-chip="alat" data-nilai="" aria-pressed="false">Cukup 1 alat masak</a>')

    kartu_html = []
    for r in resep:
        atribut = (f' data-kartu data-kategori="{" ".join(r["kategori"])}" data-menit="{int(r["menit"])}" '
                   f'data-alat="{"1" if len(r["alatMasak"]) == 1 else "0"}" data-cari-teks="{a(teks_cari(r))}"')
        kartu_html.append(kartu(r, d, atribut=atribut, tingkat="h2"))

    isi = f"""
<div class="isi">
  <div class="kepala-halaman">
    <h1>Semua Resep</h1>
    <p class="kepala-halaman__ket">Cari nama masakan, atau bahan yang kebetulan ada di kulkas kosanmu.</p>
    <form class="pencarian" role="search" action="{a(url_hal(d, 'resep/'))}" method="get">
      <label class="sr-only" for="cari-resep">Cari resep atau bahan</label>
      <input id="cari-resep" type="search" name="cari" data-cari placeholder="Contoh: telur, tempe, kecap" autocomplete="off">
      <button class="tombol" type="submit">{ikon('cari')}Cari</button>
    </form>
    <div class="saringan" role="group" aria-label="Saringan resep">{''.join(chips)}</div>
  </div>

  <div class="hasil-baris">
    <p role="status" data-status>{len(resep)} resep</p>
    <a class="tautan" href="{a(url_hal(d, 'resep/'))}" data-hapus-saring hidden>Hapus pencarian</a>
  </div>

  <div data-saring>
    <ul class="grid-resep">
      {"".join(f"<li>{k}</li>" for k in kartu_html)}
    </ul>
    <div class="kosong" data-kosong hidden>
      <span class="kosong__ikon">{ikon('cari')}</span>
      <h2>Belum ada yang cocok</h2>
      <p>Coba kata yang lebih umum, misalnya nama satu bahan: telur, tempe, atau nasi.</p>
      <a class="tombol" href="{a(url_hal(d, 'resep/'))}">Lihat semua resep</a>
    </div>
  </div>
</div>
"""
    return halaman(judul="Semua Resep | Nusantara Foodie",
                   ket="19 resep Indonesia dengan takaran jelas, alat seadanya, dan langkah yang bisa diikuti sambil tangan basah.",
                   dalam=d, aktif="resep", isi=isi)


# --- Halaman: kategori ------------------------------------------------------
def halaman_kategori() -> str:
    d = 1
    isi = f"""
<div class="isi">
  <div class="kepala-halaman">
    <h1>Semua Kategori</h1>
    <p class="kepala-halaman__ket">Pilih berdasarkan bahan utama, atau berdasarkan cara masaknya.</p>
  </div>
  <div class="grid-kategori">
    {"".join(ubin_kategori(k, d, besar=True) for k in kategori)}
    <a class="kategori-besar kategori-besar--semua" href="{a(url_hal(d, 'resep/'))}">
      <span class="kategori-besar__bulat kategori-besar__bulat--ikon">{ikon('panah')}</span>
      <span>
        <span class="kategori-besar__nama">Semua resep</span>
        <span class="kategori-besar__jumlah">{len(resep)} resep</span>
      </span>
    </a>
  </div>
</div>
"""
    return halaman(judul="Semua Kategori | Nusantara Foodie",
                   ket="Tujuh kategori resep Nusantara Foodie: ayam, telur tahu tempe, nasi dan mie, sayur, berkuah, camilan, pedas.",
                   dalam=d, aktif="resep", isi=isi)


def halaman_satu_kategori(k: dict) -> str:
    d = 2
    isinya = [r for r in resep if k["slug"] in r["kategori"]]
    isi = f"""
<div class="isi">
  <nav class="remah" aria-label="Remah roti">
    <a href="{a(url_hal(d, ''))}">Beranda</a><span aria-hidden="true">/</span>
    <a href="{a(url_hal(d, 'kategori/'))}">Kategori</a><span aria-hidden="true">/</span>
    <span>{e(k['nama'])}</span>
  </nav>
  <div class="kepala-halaman">
    <h1>{e(k['nama'])}</h1>
    <p class="kepala-halaman__ket">{len(isinya)} resep dalam kategori ini.</p>
  </div>
  <div class="hasil-baris">
    <p>{len(isinya)} resep</p>
    <a class="tautan" href="{a(url_hal(d, 'resep/'))}">Lihat semua resep</a>
  </div>
  <ul class="grid-resep">
    {"".join(f"<li>{kartu(r, d, tingkat='h2')}</li>" for r in isinya)}
  </ul>
</div>
"""
    return halaman(judul=f"{k['nama']} — Resep | Nusantara Foodie",
                   ket=f"Kumpulan resep {k['nama'].lower()} dengan takaran jelas dan alat seadanya.",
                   dalam=d, aktif="resep", isi=isi)


# --- Halaman: detail resep --------------------------------------------------
def halaman_detail(r: dict) -> str:
    d = 2
    lain = [x for x in resep if x["slug"] != r["slug"]]
    lain.sort(key=lambda x: (not set(x["kategori"]) & set(r["kategori"]), x["judul"]))
    lain = lain[:3]

    bahan = []
    for b in r["bahan"]:
        opsi = '<span class="bahan__opsi">opsional</span>' if b.get("opsional") else ""
        ganti = f'<span class="bahan__ganti">Bisa diganti {e(b["pengganti"])}.</span>' if b.get("pengganti") else ""
        bahan.append(
            f'<li><label><input type="checkbox" value="{a(b["id"])}">'
            f'<span class="bahan__teks"><span class="bahan__jumlah">{e(b["jumlah"])}</span> {e(b["nama"])}{opsi}{ganti}</span>'
            f'</label></li>')

    langkah = "".join(
        f'<li><h3>{e(l["judul"])}</h3><p>{e(l["isi"])}</p></li>' for l in r["langkah"])

    saran = "".join(f"<li>{e(s)}</li>" for s in r["saran"])

    sumber = ""
    if r.get("sumber"):
        bagian = []
        for s in r["sumber"]:
            if s.get("url"):
                bagian.append(f'<a href="{a(s["url"])}" rel="nofollow noopener">{e(s["nama"])}</a>')
            else:
                bagian.append(e(s["nama"]))
        sumber = ('<section class="bagian"><h2>Sumber</h2>'
                  f'<p class="sumber">{" · ".join(bagian)}</p></section>')

    alat = f'<div><dt>Alat masak</dt><dd>{e(", ".join(r["alatMasak"]))}</dd></div>'
    if r["alatLain"]:
        alat += f'<div><dt>Alat lain</dt><dd>{e(", ".join(r["alatLain"]))}</dd></div>'
    tunggu = ""
    if r.get("tunggu"):
        tunggu = f'<div><dt>Waktu menunggu</dt><dd>{int(r["tunggu"])} menit</dd></div>'
    total = ""
    if r.get("tunggu"):
        total = f'<div><dt>Total</dt><dd>{menit_teks(r)}</dd></div>'

    skema = json.dumps({
        "@context": "https://schema.org",
        "@type": "Recipe",
        "name": r["judul"],
        "description": r["ringkasan"],
        "recipeCategory": nama_kategori(r),
        "recipeYield": r["porsi"],
        "totalTime": f'PT{int(r["menit"]) + int(r.get("tunggu") or 0)}M',
        "recipeIngredient": [f'{b["jumlah"]} {b["nama"]}' for b in r["bahan"]],
        "recipeInstructions": [{"@type": "HowToStep", "name": l["judul"], "text": l["isi"]} for l in r["langkah"]],
        "author": {"@type": "Person", "name": "Bagus Maulana"},
    }, ensure_ascii=False)

    isi = f"""
<script type="application/ld+json">{skema}</script>
<div class="isi">
  <nav class="remah" aria-label="Remah roti">
    <a href="{a(url_hal(d, ''))}">Beranda</a><span aria-hidden="true">/</span>
    <a href="{a(url_hal(d, 'resep/'))}">Resep</a><span aria-hidden="true">/</span>
    <span>{e(r['judul'])}</span>
  </nav>

  <div class="kepala-halaman">
    <p class="mata-kecil">{e(nama_kategori(r))}</p>
    <h1>{e(r['judul'])}</h1>
    <p class="kepala-halaman__ket">{e(r['ringkasan'])}</p>
    <div class="aksi-resep">
      <button class="tombol tombol--kecil" type="button" data-hati="{a(r['slug'])}" data-label="{a(r['judul'])}" aria-pressed="false" aria-label="Simpan {a(r['judul'])} ke favorit">{ikon('hati')}<span data-teks-hati>Simpan</span></button>
      <button class="tombol-ikon" type="button" data-bagikan="{a(r['judul'])}">{ikon('bagikan')}Bagikan</button>
      <button class="tombol-ikon" type="button" data-cetak>{ikon('cetak')}Cetak</button>
    </div>
  </div>

  <figure class="foto-utama">
    <img src="{a(P(d, f"aset/img/{r['slug']}.webp"))}" alt="{a(r['alt'])}" width="1280" height="540" fetchpriority="high">
  </figure>

  <div class="isi-resep">
    <div>
      <section class="bagian" aria-labelledby="judul-bahan">
        <h2 id="judul-bahan">Bahan-bahan</h2>
        <p class="mata-kecil">Untuk {e(r['porsi'].lower())}</p>
        <ul class="bahan" data-bahan="{a(r['slug'])}">{''.join(bahan)}</ul>
      </section>

      <section class="bagian" aria-labelledby="judul-langkah">
        <h2 id="judul-langkah">Cara memasak</h2>
        <ol class="langkah">{langkah}</ol>
      </section>

      <section class="bagian" aria-labelledby="judul-saran">
        <h2 id="judul-saran">Saran</h2>
        <ul class="saran">{saran}</ul>
      </section>

      {sumber}
    </div>

    <aside class="panel-sisi">
      <div class="panel-sisi__kartu">
        <h2>Ringkasan</h2>
        <dl class="info-resep">
          <div><dt>Porsi</dt><dd>{e(r['porsi'])}</dd></div>
          <div><dt>Waktu memasak</dt><dd>{menit_saja(r)}</dd></div>
          {tunggu}
          {total}
        </dl>
      </div>
      <div class="panel-sisi__kartu">
        <h2>Alat</h2>
        <dl class="info-resep">
          {alat}
        </dl>
      </div>
      <div class="panel-sisi__kartu">
        <h2>Disimpan di browser</h2>
        <p class="sumber">Favorit dan centang bahan disimpan di perangkat ini saja. Tidak ada akun, tidak ada data yang dikirim.</p>
      </div>
    </aside>
  </div>

  <section class="seksi" aria-labelledby="judul-lain">
    {judul_seksi("Resep lain yang mirip", d, url_hal(d, "resep/"), "Semua resep")}
    <ul class="grid-resep">
      {"".join(f"<li>{kartu(x, d)}</li>" for x in lain)}
    </ul>
  </section>
</div>
"""
    return halaman(judul=f"{r['judul']} — Resep | Nusantara Foodie",
                   ket=r["ringkasan"], dalam=d, aktif="resep", isi=isi)


# --- Halaman: tentang -------------------------------------------------------
def halaman_tentang() -> str:
    d = 1
    daftar_kredit = []
    for r in resep:
        k = kredit[r["slug"]]
        daftar_kredit.append(
            f'<li><span>{e(r["judul"])}</span>'
            f'<span><a href="{a(k["url"])}" rel="nofollow noopener">{e(k["pembuat"])}</a> · '
            f'<a href="{a(k["lisensiUrl"])}" rel="nofollow noopener">{e(k["lisensi"])}</a></span></li>')
    for slug, judul in (("penjual-sayur", "Foto pedagang sayur"), ("sayur-pasar", "Foto sayur di pasar"), ("rempah", "Foto rempah")):
        k = kredit[slug]
        daftar_kredit.append(
            f'<li><span>{e(judul)}</span>'
            f'<span><a href="{a(k["url"])}" rel="nofollow noopener">{e(k["pembuat"])}</a> · '
            f'<a href="{a(k["lisensiUrl"])}" rel="nofollow noopener">{e(k["lisensi"])}</a></span></li>')

    isi = f"""
<div class="isi">
  <div class="kepala-halaman">
    <p class="mata-kecil">Tentang kami</p>
    <h1>Dibuat anak kos, untuk anak kos</h1>
    <p class="kepala-halaman__ket">Nusantara Foodie lahir dari kebiasaan gagal mengikuti resep di internet: takarannya asing, iklannya menyela di tengah langkah, dan daftar bahannya jauh di atas saat tangan sudah kotor.</p>
  </div>

  <section class="seksi">
    <div class="kisah">
      <img src="{a(P(d, 'aset/img/penjual-sayur.webp'))}" alt="Pedagang sayur di pasar tradisional" loading="lazy" width="1280" height="640">
      <div class="kisah__teks">
        <p class="mata-kecil">Kisah kuliner kami</p>
        <h2>Dari Banyumas ke dapur kos</h2>
        <p>Resep-resep di sini dikumpulkan dari dapur keluarga di Banyumas, lalu diuji ulang di kos dengan satu wajan dan satu panci.</p>
      </div>
    </div>
  </section>

  <section class="seksi">
    <div class="dua-kolom">
      <div class="dua-kolom__teks">
        <h2>Cara kami menulis resep</h2>
        <p>Setiap bahan punya takaran. Alat ditulis dari awal, bukan disisipkan di tengah langkah. Daftar bahan selalu bisa dilihat tanpa kehilangan posisi di langkah memasak.</p>
        <p>Kalau sebuah bahan boleh dilewati, kami tulis “opsional” dan sebutkan penggantinya. Kalau sebuah langkah bisa gagal, kami tulis kenapa.</p>
      </div>
      <div class="dua-kolom__foto">
        <img src="{a(P(d, 'aset/img/sayur-pasar.webp'))}" alt="Aneka sayur segar di pasar tradisional" loading="lazy" width="710" height="597">
      </div>
    </div>
  </section>

  <section class="seksi" id="kontak">
    <div class="dua-kolom">
      <div class="dua-kolom__foto">
        <img src="{a(P(d, 'aset/img/rempah.webp'))}" alt="Aneka rempah dan bumbu dapur" loading="lazy" width="710" height="597">
      </div>
      <div class="dua-kolom__teks">
        <h2>Tentang prototipe ini</h2>
        <p>Nusantara Foodie adalah prototipe untuk mata kuliah Interaksi Manusia dan Komputer. Situsnya statis: tanpa akun, tanpa pelacak, dan favorit disimpan di browser pengguna.</p>
        <p>Disusun oleh Bagus Maulana, Program Studi Teknik Informatika, Universitas Muhammadiyah Purwokerto.</p>
        <a class="tombol tombol--garis" href="{a(url_hal(d, 'resep/'))}">Mulai cari resep</a>
      </div>
    </div>
  </section>

  <section class="seksi" id="foto">
    <div class="judul-seksi">
      <h2>Kredit foto</h2>
    </div>
    <p>Semua foto berasal dari Wikimedia Commons, dipotong ke rasio 4:3. Fotonya ilustrasi, jadi hasil masakanmu bisa berbeda.</p>
    <ul class="daftar-kredit">{''.join(daftar_kredit)}</ul>
  </section>
</div>
"""
    return halaman(judul="Tentang | Nusantara Foodie",
                   ket="Kenapa Nusantara Foodie dibuat, bagaimana resepnya ditulis, dan kredit foto dari Wikimedia Commons.",
                   dalam=d, aktif="tentang", isi=isi)


# --- Halaman: favorit -------------------------------------------------------
def halaman_favorit() -> str:
    d = 1
    indeks = {r["slug"]: {"slug": r["slug"], "judul": r["judul"], "alt": r["alt"],
                          "foto": r["slug"], "menit": int(r["menit"]),
                          "kategori": nama_kategori(r)} for r in resep}
    skrip = f"""
<script type="application/json" id="indeks-resep">{json.dumps(indeks, ensure_ascii=False)}</script>"""
    isi = f"""
<div class="isi">
  <div class="kepala-halaman">
    <h1>Resep Favorit</h1>
    <p class="kepala-halaman__ket">Resep yang kamu simpan tersimpan di browser ini, bukan di server. Menghapus data browser akan menghapus daftarnya.</p>
  </div>

  <div id="favorit-kosong" class="kosong" style="margin-top:40px">
    <span class="kosong__ikon">{ikon('hati')}</span>
    <h2>Belum ada resep tersimpan</h2>
    <p>Tekan ikon hati di kartu resep mana pun, dan resepnya akan muncul di sini.</p>
    <a class="tombol" href="{a(url_hal(d, 'resep/'))}">Cari resep</a>
  </div>

  <div id="isi-favorit" hidden>
    <div class="hasil-baris"><p>Resep yang kamu simpan</p></div>
    <ul class="grid-resep" data-daftar-favorit></ul>
  </div>
</div>
"""
    return halaman(judul="Resep Favorit | Nusantara Foodie",
                   ket="Resep yang kamu simpan di Nusantara Foodie. Tersimpan di browser, tanpa akun.",
                   dalam=d, aktif="favorit", isi=isi, skrip=skrip)


# --- Halaman: blog ----------------------------------------------------------
def halaman_blog() -> str:
    d = 1
    utama = blog[0]
    sisa = blog[1:]
    isi = f"""
<div class="isi">
  <div class="kepala-halaman">
    <h1>Blog &amp; Artikel</h1>
    <p class="kepala-halaman__ket">Catatan dapur: tips, trik, dan hal-hal kecil yang membuat masakan harian lebih enak.</p>
  </div>

  <a class="blog-utama" href="{a(url_hal(d, f"blog/{utama['slug']}/"))}">
    <div class="blog-utama__foto">
      <img src="{a(P(d, f"aset/img/{utama['foto']}.webp"))}" alt="{a(utama['alt'])}" width="640" height="480">
    </div>
    <div class="blog-utama__teks">
      <p class="mata-kecil">Terbaru · {tanggal_id(utama['tanggal'])} · {utama['baca']} menit baca</p>
      <h2>{e(utama['judul'])}</h2>
      <p>{e(utama['ringkasan'])}</p>
    </div>
  </a>

  <div class="grid-blog">
    {"".join(f'''<a class="kartu-blog" href="{a(url_hal(d, f"blog/{p['slug']}/"))}">
      <span class="kartu-blog__foto"><img src="{a(P(d, f"aset/img/{p['foto']}-kecil.webp"))}" alt="{a(p['alt'])}" loading="lazy" width="600" height="450"></span>
      <span class="kartu-blog__isi">
        <span class="kartu-blog__meta">{tanggal_id(p['tanggal'])} · {p['baca']} menit baca</span>
        <h3>{e(p['judul'])}</h3>
        <p>{e(p['ringkasan'])}</p>
      </span>
    </a>''' for p in sisa)}
  </div>
</div>
"""
    return halaman(judul="Blog & Artikel | Nusantara Foodie",
                   ket="Catatan dapur Nusantara Foodie: tips memasak, cara menyimpan bahan, dan bumbu dasar.",
                   dalam=d, aktif="blog", isi=isi)


def halaman_artikel(p: dict) -> str:
    d = 2
    bagian = []
    for b in p["isi"]:
        if b["t"] == "h2":
            bagian.append(f'<h2>{e(b["isi"])}</h2>')
        else:
            bagian.append(f'<p>{e(b["isi"])}</p>')
    isi = f"""
<div class="isi">
  <article class="artikel">
    <nav class="remah" aria-label="Remah roti">
      <a href="{a(url_hal(d, ''))}">Beranda</a><span aria-hidden="true">/</span>
      <a href="{a(url_hal(d, 'blog/'))}">Blog</a><span aria-hidden="true">/</span>
      <span>Artikel</span>
    </nav>
    <h1>{e(p['judul'])}</h1>
    <div class="artikel__meta">
      <span>{tanggal_id(p['tanggal'])}</span><span>·</span><span>{p['baca']} menit baca</span>
    </div>
    <figure class="artikel__foto">
      <img src="{a(P(d, f"aset/img/{p['foto']}.webp"))}" alt="{a(p['alt'])}" width="1200" height="675" fetchpriority="high">
    </figure>
    <div class="artikel__isi">{''.join(bagian)}</div>
    <a class="artikel__balik" href="{a(url_hal(d, 'blog/'))}">{ikon('panah-kiri')}Semua artikel</a>
  </article>
</div>
"""
    return halaman(judul=f"{p['judul']} | Nusantara Foodie",
                   ket=p["ringkasan"], dalam=d, aktif="blog", isi=isi)


# --- Halaman: masuk / daftar ------------------------------------------------
def halaman_masuk(daftar: bool = False) -> str:
    d = 1
    judul = "Buat Akun" if daftar else "Masuk"
    isi_kanan = f"""
      <h1>{judul}</h1>
      <form class="form" data-prototipe>
        {f'<label>Nama lengkap<input type="text" name="nama" autocomplete="name" placeholder="Nama kamu" required></label>' if daftar else ''}
        <label>Alamat email<input type="email" name="surel" autocomplete="email" placeholder="nama@email.com" required></label>
        <label>Kata sandi
          <input type="password" name="sandi" autocomplete="{'new-password' if daftar else 'current-password'}" placeholder="Kata sandi" minlength="8" required>
          <span class="form__petunjuk">Minimal 8 karakter.</span>
        </label>
        <button class="tombol" type="submit">{judul}</button>
        <p class="form__ganti" data-kabar-prototipe hidden role="status"></p>
      </form>
      <p class="form__ganti">{'Sudah punya akun? <a href="' + a(url_hal(d, 'masuk/')) + '">Masuk</a>' if daftar else 'Belum punya akun? <a href="' + a(url_hal(d, 'daftar/')) + '">Buat akun</a>'}</p>
      <p class="form__catatan">Halaman ini cuma tampilan. Tidak ada server dan tidak ada akun yang benar-benar dibuat; resep favoritmu disimpan di browser ini.</p>
"""
    isi = f"""
<div class="isi">
  <div class="masuk">
    <div class="masuk__kiri">
      <p class="mata-kecil">Nusantara Foodie</p>
      <p class="masuk__slogan">Resep Nusantara dan dunia, di dapur kosmu</p>
      <p>Simpan resep favorit, centang bahan sambil memasak, dan temukan masakan yang cocok dengan alat yang kamu punya.</p>
      <img src="{a(P(d, 'aset/img/nasi-goreng-telur.webp'))}" alt="" loading="lazy" width="190" height="190">
    </div>
    <div class="masuk__kanan">{isi_kanan}</div>
  </div>
</div>
"""
    return halaman(judul=f"{judul} | Nusantara Foodie",
                   ket=f"Halaman {judul.lower()} Nusantara Foodie. Prototipe statis tanpa server.",
                   dalam=d, aktif="masuk", isi=isi)


# --- Halaman: 404 -----------------------------------------------------------
def halaman_404() -> str:
    d = 0
    isi = f"""
<div class="isi">
  <div class="kepala-halaman" style="padding-block:80px">
    <p class="mata-kecil">Halaman tidak ditemukan</p>
    <h1>Resepnya belum ada di buku kami</h1>
    <p class="kepala-halaman__ket">Alamat yang kamu buka tidak ada. Mungkin salah ketik, atau halamannya sudah dipindah.</p>
    <p style="margin-top:28px">
      <a class="tombol" href="{a(url_hal(d, 'resep/'))}">Cari resep</a>
      <a class="tombol tombol--garis" href="{a(url_hal(d, ''))}">Kembali ke beranda</a>
    </p>
  </div>
</div>
"""
    return halaman(judul="Halaman tidak ditemukan | Nusantara Foodie",
                   ket="Halaman yang kamu cari tidak ada di Nusantara Foodie.",
                   dalam=d, aktif="", isi=isi)


# --- Ikon situs -------------------------------------------------------------
IKON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="16" fill="#000"/>
<path d="M20 46V19h24v27" fill="none" stroke="#fff" stroke-width="3.4" stroke-linejoin="round"/>
<path d="M20 33h24" stroke="#fff" stroke-width="3.4"/>
<circle cx="32" cy="26" r="3" fill="#ff7426"/>
</svg>
"""


# --- Tulis ------------------------------------------------------------------
def tulis(jalur: str, isi: str) -> None:
    tujuan = AKAR / jalur
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.write_text(isi, encoding="utf-8")
    print(f"  {jalur:44s} {len(isi) // 1024:4d} KB")


def utama() -> None:
    print("Membangun Nusantara Foodie...")
    tulis("index.html", beranda())
    tulis("404.html", halaman_404())
    tulis("resep/index.html", halaman_resep())
    tulis("kategori/index.html", halaman_kategori())
    for k in kategori:
        tulis(f"kategori/{k['slug']}/index.html", halaman_satu_kategori(k))
    for r in resep:
        tulis(f"resep/{r['slug']}/index.html", halaman_detail(r))
    tulis("tentang/index.html", halaman_tentang())
    tulis("favorit/index.html", halaman_favorit())
    tulis("blog/index.html", halaman_blog())
    for p in blog:
        tulis(f"blog/{p['slug']}/index.html", halaman_artikel(p))
    tulis("masuk/index.html", halaman_masuk(False))
    tulis("daftar/index.html", halaman_masuk(True))

    tujuan_ikon = AKAR / "aset/ikon.svg"
    tujuan_ikon.parent.mkdir(parents=True, exist_ok=True)
    tujuan_ikon.write_text(IKON_SVG, encoding="utf-8")

    jumlah = sum(1 for _ in AKAR.rglob("*.html"))
    print(f"Selesai: {jumlah} halaman HTML.")


if __name__ == "__main__":
    utama()
