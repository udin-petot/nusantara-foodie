import Link from "next/link";
import { Foto } from "@/components/Foto";
import { DaftarResep } from "@/components/KartuResep";
import { KolomCari } from "@/components/KolomCari";
import { kategori } from "@/data/kategori";
import { resep } from "@/data/resep";
import { saring } from "@/lib/saring";

export default function Page() {
  const satuAlat = saring(resep, { satuAlat: true, cepat: true }).slice(0, 3);
  const pilihan = resep.filter((r) => !satuAlat.includes(r)).slice(0, 6);

  return (
    <>
      <section className="isi pt-5 md:pt-8">
        <div className="grid grid-cols-1 overflow-hidden rounded-kartu bg-panel md:grid-cols-2">
          <div className="flex min-w-0 flex-col justify-center p-6 py-10 md:p-10 lg:p-14">
            <h1 className="text-4xl leading-tight font-semibold tracking-tight text-balance lg:text-6xl">Masak enak di kosan</h1>
            <p className="mt-4 mb-7 max-w-md text-lg">Resep Indonesia dengan takaran jelas dan alat seadanya.</p>
            <KolomCari />
          </div>
          <Foto slug="nasi-goreng-telur" alt="Nasi goreng dengan telur mata sapi, irisan timun, dan kerupuk" sizes="(min-width: 768px) 50vw, 100vw" className="aspect-[4/3] h-full w-full" utama />
        </div>
      </section>

      <section aria-labelledby="judul-kategori" className="isi mt-14 md:mt-20">
        <h2 id="judul-kategori" className="text-3xl font-semibold tracking-tight md:text-5xl">
          Lagi pengin apa?
        </h2>
        <ul className="mt-6 grid grid-cols-2 gap-3 sm:grid-cols-3 md:gap-5 lg:grid-cols-6">
          {kategori.map((k) => (
            <li key={k.slug}>
              <Link href={`/resep?kategori=${k.slug}`} className="block rounded-foto border border-garis p-2 font-semibold transition-colors hover:border-tombol hover:bg-panel">
                <Foto slug={k.foto} alt="" sizes="(min-width: 1024px) 200px, 50vw" className="aspect-[4/3] w-full rounded-tombol" />
                <span className="block px-1 pt-3 pb-1">{k.nama}</span>
              </Link>
            </li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="judul-satu" className="isi mt-14 md:mt-20">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-x-6 gap-y-1">
          <h2 id="judul-satu" className="text-3xl font-semibold tracking-tight md:text-5xl">
            Satu alat, 30 menit
          </h2>
          <Link href="/resep?alat=1&cepat=1" className="tautan inline-flex min-h-11 items-center">
            Lihat semuanya
          </Link>
        </div>
        <DaftarResep resep={satuAlat} />
      </section>

      <section aria-labelledby="judul-lain" className="isi mt-14 md:mt-20">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-x-6 gap-y-1">
          <h2 id="judul-lain" className="text-3xl font-semibold tracking-tight md:text-5xl">
            Resep lainnya
          </h2>
          <Link href="/resep" className="tautan inline-flex min-h-11 items-center">
            Semua resep
          </Link>
        </div>
        <DaftarResep resep={pilihan} />
      </section>
    </>
  );
}
