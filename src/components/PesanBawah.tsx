"use client";

import Link from "next/link";
import { tutupPesan, usePesan } from "@/lib/pesan";
import { Ikon } from "./Ikon";

export function PesanBawah() {
  const pesan = usePesan();
  return (
    <div role="status" className="tanpa-cetak pointer-events-none fixed inset-x-0 bottom-24 z-50 flex justify-center px-4 lg:bottom-8">
      {pesan && (
        <div className="pointer-events-auto flex w-full max-w-md items-center gap-2 rounded-foto bg-teks py-2 pr-2 pl-5 text-white shadow-lg">
          <p className="flex-1">{pesan.teks}</p>
          {pesan.aksi?.href && (
            <Link href={pesan.aksi.href} onClick={tutupPesan} className="inline-flex min-h-11 items-center px-2 font-semibold underline underline-offset-4">
              {pesan.aksi.label}
            </Link>
          )}
          {pesan.aksi?.jalankan && (
            <button
              type="button"
              onClick={() => {
                pesan.aksi?.jalankan?.();
                tutupPesan();
              }}
              className="inline-flex min-h-11 items-center px-2 font-semibold underline underline-offset-4"
            >
              {pesan.aksi.label}
            </button>
          )}
          <button type="button" onClick={tutupPesan} aria-label="Tutup pesan" className="inline-flex size-11 items-center justify-center">
            <Ikon nama="tutup" />
          </button>
        </div>
      )}
    </div>
  );
}
