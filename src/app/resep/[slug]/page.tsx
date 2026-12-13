import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { AksiResep } from "@/components/AksiResep";
import { BahanHp } from "@/components/BahanHp";
import { DaftarBahan } from "@/components/DaftarBahan";
import { Foto } from "@/components/Foto";
import { Ikon } from "@/components/Ikon";
import { DaftarResep } from "@/components/KartuResep";
import { kreditFoto } from "@/data/kredit";
import { cariSlug, resep } from "@/data/resep";
import { tulisMenit } from "@/lib/saring";

export const dynamicParams = false;

export function generateStaticParams() {
  return resep.map((r) => ({ slug: r.slug }));
}

export async function generateMetadata({ params }: PageProps<"/resep/[slug]">): Promise<Metadata> {
  const r = cariSlug((await params).slug);
  return r ? { title: r.judul, description: r.ringkasan } : {};
}

export default async function Page({ params }: PageProps<"/resep/[slug]">) {
  const r = cariSlug((await params).slug);
  if (!r) notFound();

  const kredit = kreditFoto[r.slug];
  const lain = resep
    .filter((x) => x.slug !== r.slug)
    .sort((a, b) => Number(b.kategori.some((k) => r.kategori.includes(k))) - Number(a.kategori.some((k) => r.kategori.includes(k))))
    .slice(0, 3);

  return (
    <div className="isi pt-6 md:pt-10">
      <Link href="/resep" className="tautan tanpa-cetak inline-flex min-h-11 items-center">
        Semua resep
      </Link>

      <h1 className="mt-2 text-4xl font-semibold tracking-tight md:text-6xl">{r.judul}</h1>
      <p className="mt-3 max-w-prose text-lg">{r.ringkasan}</p>

      <ul className="mt-4 mb-5 flex flex-wrap gap-x-6 gap-y-2">
        {r.biaya && (
          <li>
            Rp{r.biaya.perPorsi.toLocaleString("id-ID")} per porsi <span className="text-redup">(perkiraan, {r.biaya.tanggal})</span>
          </li>
        )}
        <li className="flex items-center gap-2">
          <Ikon nama="jam" />
          {tulisMenit(r.menit)}
          {r.tunggu && <span>+ {tulisMenit(r.tunggu)} didiamkan</span>}
        </li>
        <li className="flex items-center gap-2">
          <Ikon nama="porsi" />
          {r.porsi}
        </li>
        <li className="flex items-center gap-2">
          <Ikon nama="wajan" />
          {r.alatMasak.join(" + ")}
        </li>
      </ul>

      <AksiResep slug={r.slug} judul={r.judul} />

      <div className="mt-8 gap-10 lg:grid lg:grid-cols-[minmax(0,1fr)_24rem] lg:items-start">
        <figure className="lg:col-start-1">
          <Foto slug={r.slug} alt={r.alt} sizes="(min-width: 1024px) 820px, 100vw" className="aspect-[4/3] w-full rounded-panel lg:aspect-[16/10]" utama />
          <figcaption className="mt-2 text-sm text-redup">
            Foto ilustrasi:{" "}
            <a href={kredit.url} className="underline">
              {kredit.pembuat}
            </a>
            ,{" "}
            <a href={kredit.lisensiUrl} className="underline">
              {kredit.lisensi}
            </a>
          </figcaption>
        </figure>

        <aside aria-labelledby="judul-bahan" tabIndex={0} className="mt-8 rounded-panel bg-panel p-5 lg:sticky lg:top-6 lg:col-start-2 lg:row-span-2 lg:row-start-1 lg:mt-0 lg:max-h-[calc(100dvh-3rem)] lg:overflow-y-auto">
          <h2 id="judul-bahan" className="mb-2 text-2xl font-semibold">
            Bahan
          </h2>
          <DaftarBahan bahan={r.bahan} />
        </aside>

        <div className="mt-10 lg:col-start-1">
          <section aria-labelledby="judul-alat">
            <h2 id="judul-alat" className="text-2xl font-semibold md:text-3xl">
              Alat
            </h2>
            <p className="mt-2 max-w-prose">{[...r.alatMasak, ...r.alatLain].map((a, i) => (i === 0 ? a : a.toLowerCase())).join(", ")}.</p>
          </section>

          <section id="langkah" aria-labelledby="judul-langkah" className="mt-10">
            <h2 id="judul-langkah" className="text-2xl font-semibold md:text-3xl">
              Langkah
            </h2>
            <ol className="mt-4">
              {r.langkah.map((l, i) => (
                <li key={l.judul} id={`langkah-${i + 1}`} className="grid grid-cols-[3rem_1fr] gap-x-3 border-t border-garis py-6 md:grid-cols-[4rem_1fr] md:py-8">
                  <span aria-hidden="true" className="text-4xl leading-none font-semibold tabular-nums md:text-5xl">
                    {i + 1}
                  </span>
                  <div className="max-w-prose">
                    <h3 className="text-xl leading-snug font-semibold">{l.judul}</h3>
                    <p className="mt-2 text-lg">{l.isi}</p>
                  </div>
                </li>
              ))}
            </ol>
          </section>

          {r.saran.length > 0 && (
            <section aria-labelledby="judul-saran" className="border-t border-garis pt-8">
              <h2 id="judul-saran" className="text-2xl font-semibold">
                Saran
              </h2>
              <ul className="mt-2 list-disc space-y-1 pl-5">
                {r.saran.map((s) => (
                  <li key={s}>{s}</li>
                ))}
              </ul>
            </section>
          )}

          <p className="mt-8 text-sm text-redup">
            Takaran dari{" "}
            {r.sumber.map((s, i) => (
              <span key={s.nama}>
                {i > 0 && "; "}
                {s.url ? (
                  <a href={s.url} className="underline">
                    {s.nama}
                  </a>
                ) : (
                  s.nama
                )}
              </span>
            ))}
            . Langkahnya kami tulis ulang.
          </p>
        </div>
      </div>

      <section aria-labelledby="judul-lain" className="tanpa-cetak mt-16">
        <h2 id="judul-lain" className="mb-5 text-2xl font-semibold md:text-3xl">
          Resep lain
        </h2>
        <DaftarResep resep={lain} />
      </section>

      <BahanHp bahan={r.bahan} bagian="langkah" />
    </div>
  );
}
