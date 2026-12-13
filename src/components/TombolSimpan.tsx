"use client";

import { hapus, kembalikan, simpan, useFavorit } from "@/lib/favorit";
import { tampilkanPesan } from "@/lib/pesan";
import { Ikon } from "./Ikon";

export function TombolSimpan({ slug, judul, bentuk }: { slug: string; judul: string; bentuk: "ikon" | "label" }) {
  const favorit = useFavorit();
  const tersimpan = favorit.includes(slug);

  function klik() {
    if (tersimpan) {
      const sebelumnya = favorit;
      hapus(slug);
      tampilkanPesan({ teks: "Dihapus dari Favorit", aksi: { label: "Urungkan", jalankan: () => kembalikan(sebelumnya) } });
    } else {
      simpan(slug);
      tampilkanPesan({ teks: "Tersimpan di Favorit", aksi: { label: "Lihat", href: "/favorit" } });
    }
  }

  const hati = <Ikon nama="hati" isi={tersimpan} className={`size-6 ${tersimpan ? "text-hati" : "text-redup"}`} />;

  if (bentuk === "ikon") {
    return (
      <button
        type="button"
        onClick={klik}
        aria-pressed={tersimpan}
        aria-label={`Simpan ${judul}`}
        className="inline-flex size-12 items-center justify-center rounded-full bg-white shadow-sm hover:bg-panel"
      >
        {hati}
      </button>
    );
  }
  return (
    <button type="button" onClick={klik} className="tombol-garis">
      {hati}
      {tersimpan ? "Tersimpan" : "Simpan"}
    </button>
  );
}
