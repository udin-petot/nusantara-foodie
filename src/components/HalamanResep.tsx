"use client";

import { useRouter, useSearchParams } from "next/navigation";
import { kategori } from "@/data/kategori";
import { resep } from "@/data/resep";
import { BATAS_BIAYA, BATAS_MENIT, biayaLengkap, saring } from "@/lib/saring";
import { DaftarResep } from "./KartuResep";
import { KolomCari } from "./KolomCari";

const chip =
  "inline-flex min-h-11 items-center rounded-tombol border px-4 font-medium border-redup hover:bg-panel aria-pressed:border-tombol aria-pressed:bg-tombol aria-pressed:text-white";

const saringanKosan = [
  { kunci: "alat", nama: "Cukup 1 alat masak" },
  { kunci: "cepat", nama: `Maks ${BATAS_MENIT} menit` },
  ...(biayaLengkap(resep) ? [{ kunci: "hemat", nama: `Maks Rp${BATAS_BIAYA.toLocaleString("id-ID")}` }] : []),
];

export function HalamanResep() {
  const router = useRouter();
  const q = useSearchParams();
  const cari = q.get("cari") ?? "";
  const pilih = kategori.find((k) => k.slug === q.get("kategori"));
  const nyala = (kunci: string) => q.get(kunci) === "1";

  const hasil = saring(resep, {
    cari,
    kategori: pilih?.slug,
    satuAlat: nyala("alat"),
    cepat: nyala("cepat"),
    hemat: nyala("hemat"),
  });
  const adaSaringan = Boolean(cari || pilih || saringanKosan.some((s) => nyala(s.kunci)));

  // Semua pilihan ditulis di alamat, jadi tombol Kembali mengembalikan hasil yang sama.
  function atur(kunci: string, nilai: string | null) {
    const baru = new URLSearchParams(q);
    if (nilai) baru.set(kunci, nilai);
    else baru.delete(kunci);
    const teks = baru.toString();
    router.push(teks ? `/resep?${teks}` : "/resep", { scroll: false });
  }

  return (
    <TataHalamanResep kolom={<KolomCari awal={cari} onCari={(kata) => atur("cari", kata || null)} />}>
      <div className="mt-8 space-y-4">
        <div role="group" aria-label="Kategori" className="flex flex-wrap gap-2">
          <button type="button" className={chip} aria-pressed={!pilih} onClick={() => atur("kategori", null)}>
            Semua
          </button>
          {kategori.map((k) => (
            <button key={k.slug} type="button" className={chip} aria-pressed={pilih?.slug === k.slug} onClick={() => atur("kategori", k.slug)}>
              {k.nama}
            </button>
          ))}
        </div>
        <div role="group" aria-label="Cocok untuk kosan" className="flex flex-wrap items-center gap-2">
          <span className="mr-1 text-redup">Cocok untuk kosan:</span>
          {saringanKosan.map((s) => (
            <button key={s.kunci} type="button" className={chip} aria-pressed={nyala(s.kunci)} onClick={() => atur(s.kunci, nyala(s.kunci) ? null : "1")}>
              {s.nama}
            </button>
          ))}
        </div>
      </div>

      <div className="mt-8 mb-5 flex flex-wrap items-center gap-x-5 gap-y-1">
        <p role="status" className="text-lg font-semibold">
          {hasil.length > 0
            ? `${hasil.length} resep${cari ? ` untuk "${cari}"` : ""}`
            : cari
              ? `Tidak ada resep untuk "${cari}"`
              : "Tidak ada resep yang cocok"}
        </p>
        {adaSaringan && (
          <button type="button" className="tautan inline-flex min-h-11 items-center" onClick={() => router.push("/resep", { scroll: false })}>
            Hapus pencarian
          </button>
        )}
      </div>

      {hasil.length > 0 ? (
        <DaftarResep resep={hasil} tingkat="h2" />
      ) : (
        <>
          <p className="max-w-prose">Coba kata yang lebih umum, misalnya nama satu bahan: telur, tempe, atau nasi.</p>
          <h2 className="mt-10 mb-5 text-2xl font-semibold">Mungkin kamu suka</h2>
          <DaftarResep resep={resep.slice(0, 3)} />
        </>
      )}
    </TataHalamanResep>
  );
}

/** Dipakai juga sebagai tampilan awal sebelum JavaScript siap. */
export function TataHalamanResep({ kolom, children }: { kolom: React.ReactNode; children: React.ReactNode }) {
  return (
    <div className="isi pt-10 md:pt-16">
      <h1 className="text-4xl font-semibold tracking-tight md:text-6xl">Resep</h1>
      <p className="mt-3 mb-6 text-lg text-redup">Cari nama masakan, atau bahan yang ada di kosanmu.</p>
      {kolom}
      {children}
    </div>
  );
}
