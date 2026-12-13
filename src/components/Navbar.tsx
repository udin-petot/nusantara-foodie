"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";
import { useFavorit } from "@/lib/favorit";
import { Ikon } from "./Ikon";
import { Logo } from "./Logo";
import { menu } from "./menu";

export function Navbar() {
  const path = usePathname();
  const jumlah = useFavorit().length;
  const [buka, setBuka] = useState(false);
  const aktif = (href: string) => (href === "/" ? path === "/" : path.startsWith(href));

  return (
    <header className="isi tanpa-cetak pt-4 md:pt-6">
      <div className="rounded-foto border border-tombol px-2 sm:px-3 md:px-4">
        <div className="flex min-h-16 items-center justify-between gap-1 sm:gap-2">
          <Logo />

          <nav aria-label="Menu utama" className="hidden md:block">
            <ul className="flex gap-2">
              {menu.map((m) => (
                <li key={m.href}>
                  <Link
                    href={m.href}
                    aria-current={aktif(m.href) ? "page" : undefined}
                    className="inline-flex min-h-11 items-center px-4 font-medium decoration-2 underline-offset-8 hover:underline aria-[current=page]:underline"
                  >
                    {m.nama}
                  </Link>
                </li>
              ))}
            </ul>
          </nav>

          <div className="flex items-center gap-1">
            <Link
              href="/favorit"
              aria-current={aktif("/favorit") ? "page" : undefined}
              className="inline-flex min-h-11 min-w-11 items-center justify-center gap-1.5 rounded-tombol px-1.5 font-medium sm:gap-2 sm:px-3 decoration-2 underline-offset-8 hover:bg-panel aria-[current=page]:underline"
            >
              <Ikon nama="hati" isi={jumlah > 0} className={`size-6 ${jumlah > 0 ? "text-hati" : "text-redup"}`} />
              <span className="max-[349px]:sr-only">Favorit</span>
              {jumlah > 0 && (
                <span className="tabular-nums">
                  {jumlah}
                  <span className="sr-only"> resep</span>
                </span>
              )}
            </Link>
            <button
              type="button"
              className="inline-flex size-11 items-center justify-center rounded-tombol hover:bg-panel md:hidden"
              aria-expanded={buka}
              aria-controls="menu-hp"
              aria-label={buka ? "Tutup menu" : "Buka menu"}
              onClick={() => setBuka(!buka)}
            >
              <Ikon nama={buka ? "tutup" : "menu"} className="size-6" />
            </button>
          </div>
        </div>

        <nav id="menu-hp" aria-label="Menu utama" hidden={!buka} className="border-t border-garis py-2 md:hidden">
          <ul>
            {menu.map((m) => (
              <li key={m.href}>
                <Link
                  href={m.href}
                  onClick={() => setBuka(false)}
                  aria-current={aktif(m.href) ? "page" : undefined}
                  className="flex min-h-12 items-center px-1 font-medium decoration-2 underline-offset-8 aria-[current=page]:underline"
                >
                  {m.nama}
                </Link>
              </li>
            ))}
          </ul>
        </nav>
      </div>
    </header>
  );
}
