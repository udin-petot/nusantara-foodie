/* Nusantara Foodie — aplikasi.js
   Tanpa framework. Semua fitur di bawah ini punya jalur cadangan tanpa JS:
   kategori punya halaman sendiri, dan daftar resep tetap tampil utuh. */
(function () {
  "use strict";

  var KUNCI = "nf:favorit";

  function bacaFavorit() {
    try {
      var isi = JSON.parse(localStorage.getItem(KUNCI) || "[]");
      return Array.isArray(isi) ? isi : [];
    } catch (e) {
      return [];
    }
  }

  function simpanFavorit(daftar) {
    try {
      localStorage.setItem(KUNCI, JSON.stringify(daftar));
    } catch (e) {
      /* mode privat: abaikan */
    }
  }

  var favorit = bacaFavorit();

  function sudahDisimpan(slug) {
    return favorit.indexOf(slug) !== -1;
  }

  /* --- Hati di kartu ------------------------------------------------------ */
  function segarkanHati() {
    var tombol = document.querySelectorAll("[data-hati]");
    for (var i = 0; i < tombol.length; i++) {
      var t = tombol[i];
      var slug = t.getAttribute("data-hati");
      var aktif = sudahDisimpan(slug);
      t.setAttribute("aria-pressed", aktif ? "true" : "false");
      var label = t.getAttribute("data-label") || "resep";
      t.setAttribute(
        "aria-label",
        (aktif ? "Hapus " : "Simpan ") + label + (aktif ? " dari favorit" : " ke favorit")
      );
      t.setAttribute("title", aktif ? "Hapus dari favorit" : "Simpan ke favorit");
      var teks = t.querySelector("[data-teks-hati]");
      if (teks) teks.textContent = aktif ? "Tersimpan" : "Simpan";
    }

    var hitung = document.querySelectorAll("[data-hitung-favorit]");
    for (var j = 0; j < hitung.length; j++) {
      hitung[j].textContent = favorit.length ? String(favorit.length) : "";
      var induk = hitung[j].closest("[data-ada]");
      if (induk) induk.setAttribute("data-ada", favorit.length ? "true" : "false");
    }
  }

  document.addEventListener("click", function (e) {
    var tombol = e.target.closest("[data-hati]");
    if (!tombol) return;
    e.preventDefault();
    var slug = tombol.getAttribute("data-hati");
    var posisi = favorit.indexOf(slug);
    if (posisi === -1) {
      favorit.push(slug);
      tombol.classList.remove("denyut");
      void tombol.offsetWidth;
      tombol.classList.add("denyut");
    } else {
      favorit.splice(posisi, 1);
    }
    simpanFavorit(favorit);
    segarkanHati();
    document.dispatchEvent(new CustomEvent("favorit:berubah"));
  });

  /* --- Menu ponsel -------------------------------------------------------- */
  var buka = document.querySelector("[data-buka-menu]");
  var menu = document.querySelector("[data-menu-hp]");
  if (buka && menu) {
    buka.addEventListener("click", function () {
      var terbuka = menu.getAttribute("data-buka") === "true";
      menu.setAttribute("data-buka", terbuka ? "false" : "true");
      buka.setAttribute("aria-expanded", terbuka ? "false" : "true");
      buka.setAttribute("aria-label", terbuka ? "Buka menu" : "Tutup menu");
    });
  }

  /* --- Centang bahan resep ------------------------------------------------ */
  var daftarBahan = document.querySelector("[data-bahan]");
  if (daftarBahan) {
    var slug = daftarBahan.getAttribute("data-bahan");
    var kunciCentang = "nf:centang:" + slug;
    var tersimpan = {};
    try {
      tersimpan = JSON.parse(localStorage.getItem(kunciCentang) || "{}");
    } catch (e) {
      tersimpan = {};
    }
    daftarBahan.addEventListener("change", function (e) {
      var kotak = e.target.closest("input[type=checkbox]");
      if (!kotak) return;
      tersimpan[kotak.value] = kotak.checked;
      try {
        localStorage.setItem(kunciCentang, JSON.stringify(tersimpan));
      } catch (e2) {}
    });
    var semua = daftarBahan.querySelectorAll("input[type=checkbox]");
    for (var i = 0; i < semua.length; i++) {
      if (tersimpan[semua[i].value]) semua[i].checked = true;
    }
  }

  /* --- Bagikan & cetak ---------------------------------------------------- */
  document.addEventListener("click", function (e) {
    var bagikan = e.target.closest("[data-bagikan]");
    if (bagikan) {
      e.preventDefault();
      var data = {
        title: document.title,
        text: bagikan.getAttribute("data-bagikan") || document.title,
        url: location.href,
      };
      if (navigator.share) {
        navigator.share(data).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(location.href).then(function () {
          bagikan.textContent = "Tautan disalin";
          setTimeout(function () {
            bagikan.textContent = "Bagikan";
          }, 2000);
        });
      }
      return;
    }
    var cetak = e.target.closest("[data-cetak]");
    if (cetak) {
      e.preventDefault();
      window.print();
    }
  });

  /* --- Formulir prototipe ------------------------------------------------- */
  var formProto = document.querySelectorAll("[data-prototipe]");
  for (var f = 0; f < formProto.length; f++) {
    formProto[f].addEventListener("submit", function (e) {
      e.preventDefault();
      var kabar = this.querySelector("[data-kabar-prototipe]");
      if (kabar) {
        kabar.textContent = "Ini prototipe, jadi akun belum benar-benar dibuat. Semua fitur lain bisa dicoba tanpa masuk.";
        kabar.hidden = false;
      }
    });
  }

  /* --- Langganan ---------------------------------------------------------- */
  var formLangganan = document.querySelector("[data-langganan]");
  if (formLangganan) {
    formLangganan.addEventListener("submit", function (e) {
      e.preventDefault();
      var kabar = document.querySelector("[data-kabar-langganan]");
      var surel = formLangganan.querySelector("input[type=email]");
      if (!surel || !surel.value) return;
      if (kabar) {
        kabar.textContent = "Terima kasih. Ini prototipe, jadi belum ada email yang benar-benar dikirim.";
      }
      formLangganan.reset();
    });
  }

  /* --- Saringan daftar resep ---------------------------------------------- */
  var halamanSaring = document.querySelector("[data-saring]");
  if (halamanSaring) {
    var kartu = Array.prototype.slice.call(halamanSaring.querySelectorAll("[data-kartu]"));
    var kolom = document.querySelector("[data-cari]");
    var status = document.querySelector("[data-status]");
    var kosong = document.querySelector("[data-kosong]");
    var hapus = document.querySelector("[data-hapus-saring]");
    var chip = Array.prototype.slice.call(document.querySelectorAll("[data-chip]"));
    var params = new URLSearchParams(location.search);
    var keadaan = {
      cari: (params.get("cari") || "").toLowerCase().trim(),
      cariAsli: params.get("cari") || "",
      kategori: params.get("kategori") || "",
      cepat: params.get("cepat") === "1",
      satualat: params.get("alat") === "1",
    };

    if (kolom && keadaan.cari) kolom.value = params.get("cari");

    function cocok(kartuEl) {
      var teks = (kartuEl.getAttribute("data-cari-teks") || "").toLowerCase();
      if (keadaan.cari && teks.indexOf(keadaan.cari) === -1) return false;
      if (keadaan.kategori && (kartuEl.getAttribute("data-kategori") || "").split(" ").indexOf(keadaan.kategori) === -1) return false;
      if (keadaan.cepat && Number(kartuEl.getAttribute("data-menit")) > 30) return false;
      if (keadaan.satualat && kartuEl.getAttribute("data-alat") !== "1") return false;
      return true;
    }

    function tulisAlamat() {
      var p = new URLSearchParams();
      if (keadaan.cari) p.set("cari", keadaan.cari);
      if (keadaan.kategori) p.set("kategori", keadaan.kategori);
      if (keadaan.cepat) p.set("cepat", "1");
      if (keadaan.satualat) p.set("alat", "1");
      var q = p.toString();
      history.replaceState(null, "", q ? "?" + q : location.pathname);
    }

    function jalankan() {
      var tampil = 0;
      for (var i = 0; i < kartu.length; i++) {
        var ok = cocok(kartu[i]);
        kartu[i].hidden = !ok;
        if (ok) tampil++;
      }
      if (status) {
        status.textContent = tampil + " resep" + (keadaan.cari ? ' untuk "' + keadaan.cariAsli + '"' : "");
      }
      if (kosong) kosong.hidden = tampil !== 0;
      if (hapus) hapus.hidden = !(keadaan.cari || keadaan.kategori || keadaan.cepat || keadaan.satualat);
      for (var c = 0; c < chip.length; c++) {
        var el = chip[c];
        var jenis = el.getAttribute("data-chip");
        var nilai = el.getAttribute("data-nilai");
        var aktif =
          (jenis === "kategori" && keadaan.kategori === nilai) ||
          (jenis === "cepat" && keadaan.cepat) ||
          (jenis === "alat" && keadaan.satualat);
        if (jenis === "semua") aktif = !keadaan.kategori && !keadaan.cepat && !keadaan.satualat;
        el.setAttribute("aria-pressed", aktif ? "true" : "false");
      }
      tulisAlamat();
    }

    chip.forEach(function (el) {
      el.addEventListener("click", function (e) {
        e.preventDefault();
        var jenis = el.getAttribute("data-chip");
        var nilai = el.getAttribute("data-nilai");
        if (jenis === "semua") {
          keadaan.kategori = "";
          keadaan.cepat = false;
          keadaan.satualat = false;
        } else if (jenis === "kategori") {
          keadaan.kategori = keadaan.kategori === nilai ? "" : nilai;
        } else if (jenis === "cepat") {
          keadaan.cepat = !keadaan.cepat;
        } else if (jenis === "alat") {
          keadaan.satualat = !keadaan.satualat;
        }
        jalankan();
      });
    });

    if (kolom) {
      var jeda;
      kolom.addEventListener("input", function () {
        clearTimeout(jeda);
        jeda = setTimeout(function () {
          keadaan.cari = kolom.value.toLowerCase().trim();
          keadaan.cariAsli = kolom.value.trim();
          jalankan();
        }, 180);
      });
      var formCari = kolom.closest("form");
      if (formCari) {
        formCari.addEventListener("submit", function (e) {
          e.preventDefault();
          keadaan.cari = kolom.value.toLowerCase().trim();
          keadaan.cariAsli = kolom.value.trim();
          jalankan();
        });
      }
    }

    if (hapus) {
      hapus.addEventListener("click", function (e) {
        e.preventDefault();
        keadaan = { cari: "", cariAsli: "", kategori: "", cepat: false, satualat: false };
        if (kolom) kolom.value = "";
        jalankan();
      });
    }

    jalankan();
  }

  /* --- Halaman favorit ---------------------------------------------------- */
  var wadahFavorit = document.querySelector("[data-daftar-favorit]");
  if (wadahFavorit) {
    var indeks = {};
    try {
      indeks = JSON.parse(document.getElementById("indeks-resep").textContent);
    } catch (e) {
      indeks = {};
    }

    function kartuFavorit(r) {
      return (
        '<li><article class="kartu">' +
        '<div class="kartu__foto">' +
        '<img src="../aset/img/' + r.foto + '-kecil.webp" srcset="../aset/img/' + r.foto + '-kecil.webp 600w, ../aset/img/' + r.foto + '.webp 1200w" sizes="(min-width: 1024px) 400px, (min-width: 640px) 50vw, 100vw" alt="' + r.alt + '" loading="lazy" width="600" height="450">' +
        '<button class="hati" type="button" data-hati="' + r.slug + '" data-label="' + r.judul + '" aria-pressed="true">' +
        ikonHati() +
        "</button></div>" +
        '<h2 class="kartu__judul"><a href="../resep/' + r.slug + '/index.html">' + r.judul + "</a></h2>" +
        '<ul class="kartu__meta"><li>' + ikonJam() + r.menit + " menit</li><li>" + r.kategori + "</li></ul>" +
        "</article></li>"
      );
    }

    function ikonHati() {
      return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21.2l7.8-7.7 1.1-1.1a5.5 5.5 0 0 0 0-7.8z"/></svg>';
    }
    function ikonJam() {
      return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';
    }

    function gambarFavorit() {
      var daftar = favorit
        .map(function (slug) {
          return indeks[slug];
        })
        .filter(Boolean);

      var isi = document.getElementById("isi-favorit");
      var kosongEl = document.getElementById("favorit-kosong");
      if (!isi || !kosongEl) return;

      if (!daftar.length) {
        isi.innerHTML = "";
        isi.hidden = true;
        kosongEl.hidden = false;
        return;
      }
      kosongEl.hidden = true;
      isi.hidden = false;
      isi.innerHTML = daftar.map(kartuFavorit).join("");
      segarkanHati();
    }

    document.addEventListener("favorit:berubah", gambarFavorit);
    gambarFavorit();
  }

  segarkanHati();

  /* --- Tahun di kaki ------------------------------------------------------ */
  var tahun = document.querySelector("[data-tahun]");
  if (tahun) tahun.textContent = new Date().getFullYear();
})();
