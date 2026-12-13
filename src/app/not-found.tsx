import Link from "next/link";

export default function NotFound() {
  return (
    <div className="isi pt-10 md:pt-16">
      <h1 className="text-4xl font-semibold tracking-tight md:text-6xl">Halaman ini tidak ada</h1>
      <p className="mt-3 mb-6 text-lg">Alamatnya mungkin salah ketik, atau halamannya sudah dipindah.</p>
      <Link href="/resep" className="tombol">
        Lihat semua resep
      </Link>
    </div>
  );
}
