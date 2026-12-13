import Link from "next/link";
import { Logo } from "./Logo";
import { menu } from "./menu";

export function Footer() {
  return (
    <footer className="isi tanpa-cetak mt-20 pb-10 md:mt-28">
      <div className="flex flex-col gap-4 border-t border-garis pt-8 md:flex-row md:items-center md:justify-between">
        <Logo />
        <nav aria-label="Menu bawah">
          <ul className="flex flex-wrap gap-x-6">
            {[...menu, { href: "/favorit", nama: "Favorit" }].map((m) => (
              <li key={m.href}>
                <Link href={m.href} className="inline-flex min-h-11 items-center font-medium hover:underline">
                  {m.nama}
                </Link>
              </li>
            ))}
          </ul>
        </nav>
      </div>
      <p className="mt-4 text-sm text-redup">
        Prototipe tugas kuliah, 2026. Foto dari Wikimedia Commons, <Link href="/tentang#foto" className="tautan">lihat kreditnya</Link>.
      </p>
    </footer>
  );
}
