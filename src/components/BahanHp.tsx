"use client";

import { useEffect, useRef, useState } from "react";
import type { Bahan } from "@/data/tipe";
import { DaftarBahan } from "./DaftarBahan";
import { Ikon } from "./Ikon";

/**
 * Di HP bahan ada jauh di atas langkah. Tombol ini membuka bahan di atas halaman,
 * jadi posisi bacanya tidak berubah saat ditutup.
 */
export function BahanHp({ bahan, bagian }: { bahan: Bahan[]; bagian: string }) {
  const dialog = useRef<HTMLDialogElement>(null);
  const [terlihat, setTerlihat] = useState(false);

  useEffect(() => {
    const target = document.getElementById(bagian);
    if (!target) return;
    const pengamat = new IntersectionObserver(([e]) => setTerlihat(e.isIntersecting), { rootMargin: "0px 0px -35% 0px" });
    pengamat.observe(target);
    return () => pengamat.disconnect();
  }, [bagian]);

  return (
    <div className="tanpa-cetak lg:hidden">
      {terlihat && (
        <div className="fixed inset-x-0 bottom-0 z-40 border-t border-garis bg-white p-3">
          <button type="button" className="tombol w-full" onClick={() => dialog.current?.showModal()}>
            Lihat bahan
          </button>
        </div>
      )}
      <dialog
        ref={dialog}
        aria-labelledby="judul-bahan-hp"
        onClick={(e) => e.target === e.currentTarget && dialog.current?.close()}
        className="m-0 mt-auto max-h-[80dvh] w-full max-w-none overflow-y-auto overscroll-contain rounded-t-panel bg-white p-0 text-teks backdrop:bg-black/50"
      >
        <div className="p-5 pt-2">
          <div className="sticky top-0 flex items-center justify-between bg-white py-2">
            <h2 id="judul-bahan-hp" className="text-2xl font-semibold">
              Bahan
            </h2>
            <button type="button" autoFocus className="inline-flex size-11 items-center justify-center rounded-tombol hover:bg-panel" aria-label="Tutup bahan" onClick={() => dialog.current?.close()}>
              <Ikon nama="tutup" className="size-6" />
            </button>
          </div>
          <DaftarBahan bahan={bahan} />
        </div>
      </dialog>
    </div>
  );
}
