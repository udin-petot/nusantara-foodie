"use client";

import Link from "next/link";
import { cariSlug } from "@/data/resep";
import type { Resep } from "@/data/tipe";
import { useFavorit } from "@/lib/favorit";
import { Ikon } from "./Ikon";
import { DaftarResep } from "./KartuResep";

export function DaftarFavorit() {
  const isi = useFavorit()
    .map(cariSlug)
    .filter((r): r is Resep => r !== undefined);

  if (isi.length === 0) {
    return (
      <div className="mt-8 flex flex-col items-start gap-4 rounded-panel bg-panel p-6 md:p-10">
        <Ikon nama="hati" className="size-10 text-hati" />
        <h2 className="text-2xl font-semibold">Belum ada resep tersimpan</h2>
        <p>Tekan ikon hati di kartu resep untuk menyimpannya di sini.</p>
        <Link href="/resep" className="tombol">
          Jelajahi resep
        </Link>
      </div>
    );
  }
  return (
    <>
      <p className="mt-3 mb-8 text-lg text-redup">{isi.length} resep. Tersimpan di perangkat ini.</p>
      <DaftarResep resep={isi} tingkat="h2" />
    </>
  );
}
