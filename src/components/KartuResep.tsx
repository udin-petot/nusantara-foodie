import Link from "next/link";
import type { Resep } from "@/data/tipe";
import { totalMenit, tulisMenit } from "@/lib/saring";
import { Foto } from "./Foto";
import { Ikon } from "./Ikon";
import { TombolSimpan } from "./TombolSimpan";

export function KartuResep({ resep: r, tingkat = "h3" }: { resep: Resep; tingkat?: "h2" | "h3" }) {
  const Judul = tingkat;
  return (
    <article className="relative flex h-full flex-col rounded-foto border border-tombol p-3 transition-colors hover:bg-panel md:rounded-kartu md:p-4">
      <Foto
        slug={r.slug}
        alt={r.alt}
        sizes="(min-width: 1024px) 400px, (min-width: 640px) 50vw, 100vw"
        className="aspect-[4/3] w-full rounded-tombol md:rounded-foto"
      />
      <div className="absolute top-5 right-5 z-10 md:top-7 md:right-7">
        <TombolSimpan slug={r.slug} judul={r.judul} bentuk="ikon" />
      </div>
      <div className="flex flex-1 flex-col px-1 pt-4 pb-1 md:px-2">
        <Judul className="text-xl leading-snug font-semibold md:text-2xl">
          <Link href={`/resep/${r.slug}`} className="after:absolute after:inset-0 after:rounded-foto md:after:rounded-kartu">
            {r.judul}
          </Link>
        </Judul>
        <ul className="mt-auto flex flex-wrap gap-x-5 gap-y-1 pt-3 text-redup">
          {r.biaya && <li>Rp{r.biaya.perPorsi.toLocaleString("id-ID")} per porsi</li>}
          <li className="flex items-center gap-2">
            <Ikon nama="wajan" />
            {r.alatMasak.join(" + ")}
          </li>
          <li className="flex items-center gap-2">
            <Ikon nama="jam" />
            {tulisMenit(totalMenit(r))}
          </li>
        </ul>
      </div>
    </article>
  );
}

export function DaftarResep({ resep, tingkat }: { resep: Resep[]; tingkat?: "h2" | "h3" }) {
  return (
    <ul className="grid gap-5 sm:grid-cols-2 md:gap-8 lg:grid-cols-3">
      {resep.map((r) => (
        <li key={r.slug}>
          <KartuResep resep={r} tingkat={tingkat} />
        </li>
      ))}
    </ul>
  );
}
