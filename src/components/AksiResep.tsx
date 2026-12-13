"use client";

import { tampilkanPesan } from "@/lib/pesan";
import { Ikon } from "./Ikon";
import { TombolSimpan } from "./TombolSimpan";

export function AksiResep({ slug, judul }: { slug: string; judul: string }) {
  async function bagikan() {
    const alamat = window.location.origin + window.location.pathname;
    try {
      await navigator.clipboard.writeText(alamat);
      tampilkanPesan({ teks: "Tautan disalin" });
    } catch {
      tampilkanPesan({ teks: "Gagal menyalin. Salin dari kolom alamat browser." });
    }
  }

  return (
    <div className="tanpa-cetak flex flex-wrap gap-2">
      <TombolSimpan slug={slug} judul={judul} bentuk="label" />
      <button type="button" className="tombol-garis" onClick={bagikan}>
        <Ikon nama="bagikan" />
        Bagikan
      </button>
      <button type="button" className="tombol-garis" onClick={() => window.print()}>
        <Ikon nama="cetak" />
        Cetak
      </button>
    </div>
  );
}
