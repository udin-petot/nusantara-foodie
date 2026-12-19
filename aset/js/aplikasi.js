/* Nusantara Foodie: aplikasi.js
   JavaScript biasa, tanpa framework. Satu file untuk semua halaman; setiap
   bagian hanya jalan kalau elemennya ada di halaman itu.

   Data pengguna disimpan di localStorage, yaitu penyimpanan di browser:
     nf:favorit         daftar slug resep yang disimpan
     nf:centang:<slug>  bahan yang sudah dicentang di satu resep
     nf:akun            nama dan email (tanpa sandi)
     nf:masuk           true kalau sedang masuk                               */
"use strict";

const cari = (pilih, induk = document) => induk.querySelector(pilih);
const semua = (pilih, induk = document) => [...induk.querySelectorAll(pilih)];
const akar = document.body.dataset.akar; // "", "../", atau "../../"

/* --- Animasi ------------------------------------------------------------------ */
// false kalau pengguna meminta gerakan dikurangi di pengaturan perangkatnya.
const bolehGerak = !matchMedia("(prefers-reduced-motion: reduce)").matches;
const NAIK = [{ opacity: 0, transform: "translateY(22px)" }, { opacity: 1, transform: "none" }];
const DENYUT = [{ transform: "scale(1)" }, { transform: "scale(1.35)" }, { transform: "scale(1)" }];

function gerakkan(elemen, gambar, lama, jeda = 0) {
  if (bolehGerak) elemen.animate(gambar, { duration: lama, delay: jeda, easing: "cubic-bezier(.2, .7, .3, 1)", fill: "backwards" });
}

/* --- Penyimpanan ---------------------------------------------------------- */
function baca(kunci, bawaan) {
  try {
    return JSON.parse(localStorage.getItem(kunci)) ?? bawaan;
  } catch {
    return bawaan; // isi rusak, atau browser menolak localStorage
  }
}

function simpan(kunci, nilai) {
  try {
    localStorage.setItem(kunci, JSON.stringify(nilai));
  } catch {
    /* mode privat yang ketat: fitur tetap jalan, hanya tidak diingat */
  }
}

/* --- Pesan singkat di bawah layar ------------------------------------------ */
let jedaPesan;

function tampilkanPesan(teks, aksi) {
  cari(".pesan")?.remove();
  const kotak = document.createElement("div");
  kotak.className = "pesan";
  kotak.setAttribute("role", "status");
  document.body.append(kotak);

  const tulisan = document.createElement("span");
  tulisan.textContent = teks;
  kotak.append(tulisan);
  if (aksi) kotak.append(aksi);

  clearTimeout(jedaPesan);
  jedaPesan = setTimeout(() => kotak.remove(), 6000);
}

function buatTautan(teks, alamat) {
  const a = document.createElement("a");
  a.textContent = teks;
  a.href = alamat;
  return a;
}

function buatTombol(teks, saatDitekan) {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = teks;
  b.addEventListener("click", saatDitekan);
  return b;
}

/* --- Favorit ----------------------------------------------------------------- */
let favorit = baca("nf:favorit", []);
if (!Array.isArray(favorit)) favorit = [];

function perbaruiHati() {
  for (const tombol of semua("[data-hati]")) {
    const tersimpan = favorit.includes(tombol.dataset.hati);
    const judul = tombol.dataset.judul;
    tombol.setAttribute("aria-pressed", tersimpan);
    const teks = cari("[data-teks-hati]", tombol);
    if (teks) teks.textContent = tersimpan ? "Tersimpan" : "Simpan";
    else tombol.setAttribute("aria-label", tersimpan ? `Hapus ${judul} dari favorit` : `Simpan ${judul} ke favorit`);
  }
  // Ada dua tautan Favorit: di navbar atas (laptop) dan navbar bawah (HP).
  for (const tautan of semua("[data-tautan-favorit]")) {
    const angka = cari("[data-jumlah-favorit]", tautan);
    angka.textContent = favorit.length;
    angka.hidden = favorit.length === 0;
    tautan.setAttribute("aria-label", `Favorit, ${favorit.length} resep`);
  }
}

function ubahFavorit(daftarBaru) {
  favorit = daftarBaru;
  simpan("nf:favorit", favorit);
  perbaruiHati();
  gambarFavorit();
}

document.addEventListener("click", (kejadian) => {
  const tombol = kejadian.target.closest("[data-hati]");
  if (!tombol) return;
  const slug = tombol.dataset.hati;

  if (favorit.includes(slug)) {
    const sebelumnya = favorit;
    ubahFavorit(favorit.filter((x) => x !== slug));
    tampilkanPesan("Dihapus dari Favorit", buatTombol("Urungkan", () => {
      ubahFavorit(sebelumnya);
      cari(".pesan")?.remove();
    }));
  } else {
    ubahFavorit([...favorit, slug]);
    gerakkan(cari("svg", tombol), DENYUT, 350);
    for (const angka of semua("[data-jumlah-favorit]")) gerakkan(angka, DENYUT, 350);
    tampilkanPesan("Tersimpan di Favorit", buatTautan("Lihat", `${akar}favorit/index.html`));
  }
});

function gambarFavorit() {
  const halaman = cari("[data-favorit]");
  if (!halaman) return;
  const kisi = cari("[data-kisi]", halaman);
  const urutan = cari("#urut").value;
  const butir = semua("[data-slug]", kisi);

  butir.sort((a, b) => {
    if (urutan === "cepat") return a.dataset.menit - b.dataset.menit;
    if (urutan === "nama") return a.dataset.nama.localeCompare(b.dataset.nama, "id");
    return favorit.indexOf(b.dataset.slug) - favorit.indexOf(a.dataset.slug);
  });
  for (const li of butir) {
    li.hidden = !favorit.includes(li.dataset.slug);
    kisi.append(li); // memindahkan <li> ke urutan barunya
  }

  const jumlah = butir.filter((li) => !li.hidden).length;
  cari("[data-ringkas]").textContent = jumlah ? `${jumlah} resep tersimpan di perangkat ini` : "Belum ada resep tersimpan";
  cari("[data-urut]").hidden = jumlah < 2;
  cari("[data-favorit-kosong]").hidden = jumlah > 0;
}

cari("#urut")?.addEventListener("change", gambarFavorit);

/* --- Mencocokkan kata kunci ----------------------------------------------------- */
// Setiap kata yang diketik harus menjadi awal dari salah satu kata di teksnya.
// "telur kecap" cocok dengan resep yang punya telur dan kecap sekaligus.
const pecahKata = (teks) => teks.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);

function cocok(teks, kunci) {
  const kata = pecahKata(teks);
  return pecahKata(kunci).every((k) => kata.some((x) => x.startsWith(k)));
}

/* --- Halaman Semua Resep: pencarian, saringan, dan nomor halaman ------------------ */
const daftarResep = cari("[data-daftar-resep]");
if (daftarResep) {
  const PER_HALAMAN = 8; // ditambah satu kartu promo menjadi 9 kotak
  const kolom = cari("[data-cari]");
  const butir = semua("[data-resep]", daftarResep);
  const nomor = cari("[data-nomor]");
  let keadaan;

  // Alamat halaman menyimpan pencarian, misalnya ?cari=ayam&kategori=pedas,
  // supaya tombol Kembali di browser membawa hasil yang sama.
  const bacaAlamat = () => {
    const p = new URLSearchParams(location.search);
    keadaan = {
      cari: p.get("cari") ?? "",
      kategori: p.get("kategori") ?? "",
      cepat: p.has("cepat"),
      satualat: p.has("satualat"),
      hal: Number(p.get("hal")) || 1,
    };
    kolom.value = keadaan.cari;
  };

  const tulisAlamat = () => {
    const p = new URLSearchParams();
    if (keadaan.cari) p.set("cari", keadaan.cari);
    if (keadaan.kategori) p.set("kategori", keadaan.kategori);
    if (keadaan.cepat) p.set("cepat", "1");
    if (keadaan.satualat) p.set("satualat", "1");
    if (keadaan.hal > 1) p.set("hal", keadaan.hal);
    const ekor = p.toString();
    history.replaceState(null, "", ekor ? `?${ekor}` : location.pathname);
  };

  const gambar = () => {
    const lolos = butir.filter((li) =>
      cocok(li.dataset.teks, keadaan.cari) &&
      (!keadaan.kategori || li.dataset.kelompok.split(" ").includes(keadaan.kategori)) &&
      (!keadaan.cepat || Number(li.dataset.menit) <= 30) &&
      (!keadaan.satualat || li.dataset.alat === "1"));

    const menyaring = Boolean(keadaan.cari || keadaan.kategori || keadaan.cepat || keadaan.satualat);
    const jumlahHalaman = menyaring ? 1 : Math.ceil(lolos.length / PER_HALAMAN);
    keadaan.hal = Math.min(Math.max(keadaan.hal, 1), jumlahHalaman);
    const awal = (keadaan.hal - 1) * PER_HALAMAN;
    const tampil = menyaring ? lolos : lolos.slice(awal, awal + PER_HALAMAN);

    for (const li of butir) {
      const baruTampil = li.hidden && tampil.includes(li);
      li.hidden = !tampil.includes(li);
      if (baruTampil) gerakkan(li, NAIK, 300);
    }
    cari("[data-promo]").hidden = menyaring || keadaan.hal > 1;
    cari("[data-tercepat]").hidden = menyaring || keadaan.hal > 1;

    const kosong = lolos.length === 0;
    const untuk = keadaan.cari ? ` untuk "${keadaan.cari}"` : "";
    cari("[data-status]").textContent = `${lolos.length} resep${untuk}`;
    cari("[data-kosong]").hidden = !kosong;
    cari("[data-judul-kosong]").textContent = keadaan.cari ? `Tidak ada resep${untuk}` : "Tidak ada resep yang cocok";
    cari(".hasil [data-hapus]").hidden = !menyaring;

    for (const pil of semua("[data-kategori]")) pil.setAttribute("aria-pressed", pil.dataset.kategori === keadaan.kategori);
    for (const pil of semua("[data-saring]")) pil.setAttribute("aria-pressed", keadaan[pil.dataset.saring]);

    nomor.hidden = jumlahHalaman < 2;
    nomor.replaceChildren(...Array.from({ length: jumlahHalaman }, (_, i) => {
      const tombol = buatTombol(i + 1, () => {
        ubah({ hal: i + 1 });
        cari(".hasil").scrollIntoView();
        cari("[aria-current]", nomor).focus({ preventScroll: true });
      });
      tombol.setAttribute("aria-label", `Halaman ${i + 1}`);
      if (i + 1 === keadaan.hal) tombol.setAttribute("aria-current", "page");
      return tombol;
    }));
  };

  const ubah = (perubahan) => {
    keadaan = { ...keadaan, hal: 1, ...perubahan };
    gambar();
    tulisAlamat();
  };

  for (const pil of semua("[data-kategori]")) pil.addEventListener("click", () => ubah({ kategori: pil.dataset.kategori }));
  for (const pil of semua("[data-saring]")) pil.addEventListener("click", () => ubah({ [pil.dataset.saring]: !keadaan[pil.dataset.saring] }));
  for (const tombol of semua("[data-hapus]")) {
    tombol.addEventListener("click", () => {
      kolom.value = "";
      ubah({ cari: "", kategori: "", cepat: false, satualat: false });
      kolom.focus();
    });
  }
  kolom.addEventListener("input", () => ubah({ cari: kolom.value.trim() }));
  kolom.form.addEventListener("submit", (kejadian) => {
    kejadian.preventDefault();
    ubah({ cari: kolom.value.trim() });
    cari(".hasil").scrollIntoView();
  });

  bacaAlamat();
  gambar();
  // Di HP baris kategori bisa digeser; pastikan kategori yang terpilih kelihatan.
  const baris = cari(".saringan");
  const terpilih = cari('[aria-pressed="true"]', baris);
  baris.scrollLeft = terpilih.offsetLeft - baris.offsetLeft - 24;
}

/* --- Halaman Blog: pencarian artikel ------------------------------------------------- */
if (cari("[data-blog]")) {
  const kolom = cari("[data-cari]");
  const gambar = () => {
    const kunci = kolom.value.trim();
    let jumlah = 0;
    for (const bagian of semua("[data-bagian]")) {
      const artikel = semua("[data-artikel]", bagian);
      for (const li of artikel) li.hidden = !cocok(li.dataset.teks, kunci);
      const tampil = artikel.filter((li) => !li.hidden).length;
      bagian.hidden = tampil === 0;
      jumlah += tampil;
    }
    cari("[data-status-blog]").textContent = kunci ? `${jumlah} artikel untuk "${kunci}"` : "";
    cari("[data-kosong-blog]").hidden = jumlah > 0;
  };
  kolom.value = new URLSearchParams(location.search).get("cari") ?? "";
  kolom.addEventListener("input", gambar);
  kolom.form.addEventListener("submit", (kejadian) => {
    kejadian.preventDefault();
    gambar();
  });
  cari("[data-hapus-blog]").addEventListener("click", () => {
    kolom.value = "";
    gambar();
    kolom.focus();
  });
  gambar();
}

/* --- Beranda: slide resep populer ---------------------------------------------------------- */
const populer = cari("[data-populer]");
if (populer) {
  const jalur = cari("[data-jalur-populer]", populer);
  const slide = [...jalur.children];
  const titik = semua("[data-titik]", populer);
  const [kiri, kanan] = semua("[data-geser-populer]", populer);
  let aktif = 0;

  const tandai = () => {
    // Slide yang aktif adalah yang tepi kirinya paling dekat dengan slide pertama saat belum digeser.
    const jarak = slide.map((x) => Math.abs(x.offsetLeft - slide[0].offsetLeft - jalur.scrollLeft));
    const terdekat = jarak.indexOf(Math.min(...jarak));
    if (terdekat !== aktif) gerakkan(cari(".hero__foto img", slide[terdekat]), [{ transform: "scale(1.07)" }, { transform: "none" }], 900);
    aktif = terdekat;
    titik.forEach((t, i) => t.setAttribute("aria-current", i === aktif));
    kiri.disabled = aktif === 0;
    kanan.disabled = aktif === slide.length - 1;
  };
  const tampilkan = (nomor) => {
    jalur.scrollTo({ left: slide[nomor].offsetLeft - slide[0].offsetLeft, behavior: bolehGerak ? "smooth" : "auto" });
  };

  kiri.addEventListener("click", () => tampilkan(aktif - 1));
  kanan.addEventListener("click", () => tampilkan(aktif + 1));
  titik.forEach((t, i) => t.addEventListener("click", () => tampilkan(i)));
  jalur.addEventListener("scroll", tandai, { passive: true });
  tandai();
}

/* --- Baris kartu yang bisa digeser ------------------------------------------------------ */
for (const baris of semua("[data-geser]")) {
  const jalur = cari("[data-jalur]", baris);
  const [kiri, kanan] = semua("[data-arah]", baris);
  const periksa = () => {
    kiri.disabled = jalur.scrollLeft < 8;
    kanan.disabled = jalur.scrollLeft + jalur.clientWidth > jalur.scrollWidth - 8;
  };
  for (const tombol of [kiri, kanan]) {
    tombol.addEventListener("click", () => {
      jalur.scrollBy({ left: tombol.dataset.arah * jalur.clientWidth, behavior: bolehGerak ? "smooth" : "auto" });
    });
  }
  jalur.addEventListener("scroll", periksa, { passive: true });
  new ResizeObserver(periksa).observe(jalur);
}

/* --- Detail resep: centang bahan, lembar bahan di HP, bagikan, cetak --------------------- */
const daftarBahan = cari("[data-bahan]");
if (daftarBahan) {
  const kunci = `nf:centang:${daftarBahan.dataset.bahan}`;
  const centang = baca(kunci, {});
  const terapkan = () => {
    for (const kotak of semua("[data-bahan] input")) kotak.checked = Boolean(centang[kotak.value]);
  };

  // Di HP, daftar bahan disalin ke lembar yang muncul dari bawah layar.
  const lembar = cari("[data-lembar]");
  cari("[data-isi-lembar]").append(daftarBahan.cloneNode(true));
  cari("[data-buka-bahan]").addEventListener("click", () => lembar.showModal());

  document.addEventListener("change", (kejadian) => {
    if (!kejadian.target.closest("[data-bahan]")) return;
    centang[kejadian.target.value] = kejadian.target.checked;
    simpan(kunci, centang);
    terapkan(); // samakan centang di panel dan di lembar
  });
  terapkan();

  // Tombol "Lihat bahan" hanya muncul selama bagian langkah terlihat.
  const bar = cari("[data-bar-bahan]");
  new IntersectionObserver(([langkah]) => { bar.hidden = !langkah.isIntersecting; }, { rootMargin: "0px 0px -35% 0px" })
    .observe(cari("[data-langkah]"));
}

cari("[data-cetak]")?.addEventListener("click", () => window.print());

cari("[data-bagikan]")?.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(location.href);
    tampilkanPesan("Tautan disalin");
  } catch {
    tampilkanPesan("Tautan gagal disalin. Salin dari kolom alamat browser.");
  }
});

/* --- Dialog: tutup lewat tombol silang atau klik di luar kotak ----------------------------- */
for (const dialog of semua("dialog")) {
  dialog.addEventListener("click", (kejadian) => {
    if (kejadian.target === dialog || kejadian.target.closest("[data-tutup]")) dialog.close();
  });
}

/* --- Menu profil ---------------------------------------------------------------------------- */
const menuProfil = cari("#menu-profil");
const tombolProfil = cari("[data-inisial]");

function aturProfil(terbuka) {
  menuProfil.hidden = !terbuka;
  tombolProfil.setAttribute("aria-expanded", terbuka);
}

tombolProfil.addEventListener("click", () => aturProfil(menuProfil.hidden));
document.addEventListener("click", (kejadian) => {
  if (!kejadian.target.closest("[data-profil]")) aturProfil(false);
});
document.addEventListener("keydown", (kejadian) => {
  if (kejadian.key !== "Escape" || menuProfil.hidden) return;
  aturProfil(false);
  tombolProfil.focus();
});

/* --- Akun (simulasi, tanpa server) ---------------------------------------------------------------- */
const dialogAkun = cari("[data-dialog-akun]");

function perbaruiAkun() {
  const akun = baca("nf:akun", null);
  const masuk = Boolean(akun && baca("nf:masuk", false));
  cari("[data-tamu]").hidden = masuk;
  cari("[data-profil]").hidden = !masuk;
  if (!masuk) return;
  cari("[data-nama]").textContent = akun.nama;
  cari("[data-email]").textContent = akun.email;
  tombolProfil.textContent = akun.nama.split(/\s+/).slice(0, 2).map((kata) => kata[0]).join("").toUpperCase();
  tombolProfil.setAttribute("aria-label", `Akun ${akun.nama}`);
}

// Di halaman Masuk dan Daftar tidak ada dialog, jadi tautannya jalan seperti biasa.
if (dialogAkun) {
  for (const tautan of semua("[data-buka-akun]")) {
    tautan.addEventListener("click", (kejadian) => {
      kejadian.preventDefault();
      for (const panel of semua("[data-panel]", dialogAkun)) panel.hidden = panel.dataset.panel !== tautan.dataset.bukaAkun;
      if (!dialogAkun.open) dialogAkun.showModal();
      cari("[data-panel]:not([hidden]) input", dialogAkun).focus();
    });
  }
}

for (const tombol of semua("[data-lihat-sandi]")) {
  tombol.addEventListener("click", () => {
    const isian = tombol.previousElementSibling;
    const terlihat = isian.type === "password";
    isian.type = terlihat ? "text" : "password";
    tombol.setAttribute("aria-pressed", terlihat);
  });
}

for (const formulir of semua("[data-form-akun]")) {
  const pesanSalah = cari("[data-salah]", formulir);
  formulir.addEventListener("input", () => { pesanSalah.hidden = true; });
  formulir.addEventListener("submit", (kejadian) => {
    kejadian.preventDefault();
    const { nama, email, sandi, ulang } = Object.fromEntries(new FormData(formulir));
    const tersimpan = baca("nf:akun", null);
    let salah = "";

    if (formulir.dataset.formAkun === "daftar") {
      if (!nama.trim()) salah = "Nama masih kosong.";
      else if (sandi !== ulang) salah = "Kedua sandi belum sama. Ketik ulang sandinya.";
      else simpan("nf:akun", { nama: nama.trim(), email });
    } else if (tersimpan?.email.toLowerCase() !== email.toLowerCase()) {
      salah = "Email ini belum terdaftar di browser ini. Buat akun dulu.";
    }
    if (salah) {
      pesanSalah.textContent = salah;
      pesanSalah.hidden = false;
      return;
    }

    simpan("nf:masuk", true);
    formulir.reset();
    perbaruiAkun();
    if (dialogAkun) {
      dialogAkun.close();
      tampilkanPesan(`Halo, ${baca("nf:akun", { nama: "kamu" }).nama}`);
    } else {
      location.href = `${akar}index.html`;
    }
  });
}

cari("[data-keluar]").addEventListener("click", () => {
  simpan("nf:masuk", false);
  perbaruiAkun();
  tampilkanPesan("Kamu sudah keluar");
});

/* --- Berlangganan (simulasi) -------------------------------------------------------------------------- */
cari("[data-langganan]")?.addEventListener("submit", (kejadian) => {
  kejadian.preventDefault();
  kejadian.target.reset();
  cari("[data-kabar-langganan]").textContent = "Terima kasih! Ini prototipe, jadi belum ada email yang dikirim.";
});

/* --- Jalankan saat halaman dibuka ------------------------------------------------------------------------ */
perbaruiHati();
gambarFavorit();
perbaruiAkun();

/* --- Muncul saat digulir ---------------------------------------------------------------------------------- */
// Elemen yang masih di bawah layar disembunyikan dulu, lalu naik pelan saat mulai terlihat.
// Yang sudah terlihat sejak awal dibiarkan, supaya halaman tidak berkedip saat dibuka.
if (bolehGerak) {
  const sasaran = semua(`.judul-seksi, .judul-tengah, .kisi > li, .ubin-baris > li, .ubin-semua > li, .koki > *, .kisah > *,
    .langganan, .geser, .blog-bagian > h2, .detail__langkah > h2, .langkah > li, .saran, .artikel__isi > *, .cerita__atas > *,
    .alasan > h2, .alasan li, .dapur > li, .kaki__atas > *`).filter((x) => x.getBoundingClientRect().top > innerHeight || x.closest("[hidden]"));

  const pengamat = new IntersectionObserver((daftar) => {
    let urutan = 0; // elemen yang muncul bersamaan diberi jeda kecil supaya tampil bergiliran
    for (const { target, isIntersecting, boundingClientRect } of daftar) {
      if (!isIntersecting) continue;
      pengamat.unobserve(target);
      target.classList.remove("belum-muncul");
      if (boundingClientRect.bottom > 0) gerakkan(target, NAIK, 450, Math.min(urutan++, 4) * 50);
    }
  }, { rootMargin: "99999px 0px -6% 0px" }); // yang sudah terlewati saat menggulir cepat ikut dimunculkan

  for (const x of sasaran) {
    x.classList.add("belum-muncul");
    pengamat.observe(x);
  }
}
