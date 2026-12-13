import type { Metadata } from "next";
import Link from "next/link";
import { kreditFoto } from "@/data/kredit";
import { resep } from "@/data/resep";

export const metadata: Metadata = { title: "Tentang" };

export default function Page() {
  return (
    <div className="isi pt-10 md:pt-16">
      <h1 className="max-w-4xl text-4xl font-semibold tracking-tight md:text-6xl">Dibuat anak kos, untuk anak kos</h1>
      <div className="mt-6 max-w-prose space-y-4 text-lg">
        <p>Kami sering gagal mengikuti resep di internet. Takarannya asing, iklannya menyela di antara bahan dan langkah, dan daftar bahannya jauh di atas saat tangan sudah kotor.</p>
        <p>Jadi di sini setiap bahan punya takaran, alatnya ditulis dari awal, dan daftar bahan selalu bisa dilihat tanpa kehilangan posisi di langkah memasak.</p>
        <p>Nusantara Foodie adalah prototipe untuk mata kuliah Interaksi Manusia dan Komputer. Tidak ada akun, dan kami tidak mengumpulkan data kamu.</p>
      </div>
      <Link href="/resep" className="tombol mt-8">
        Cari resep
      </Link>

      <section id="foto" aria-labelledby="judul-foto" className="mt-16">
        <h2 id="judul-foto" className="text-2xl font-semibold md:text-3xl">
          Kredit foto
        </h2>
        <p className="mt-2">Semua foto berasal dari Wikimedia Commons dan dipotong. Fotonya ilustrasi, jadi hasil masakanmu bisa berbeda.</p>
        <ul className="mt-4 divide-y divide-garis border-y border-garis">
          {resep.map((r) => {
            const k = kreditFoto[r.slug];
            return (
              <li key={r.slug} className="flex flex-wrap gap-x-4 gap-y-1 py-3">
                <span className="w-full font-semibold sm:w-64">{r.judul}</span>
                <a href={k.url} className="underline">
                  {k.pembuat}
                </a>
                <a href={k.lisensiUrl} className="underline">
                  {k.lisensi}
                </a>
              </li>
            );
          })}
        </ul>
      </section>
    </div>
  );
}
