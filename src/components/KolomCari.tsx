"use client";

import { useRouter } from "next/navigation";
import type { FormEvent } from "react";

type Props = { awal?: string; onCari?: (kata: string) => void };

/** Tanpa onCari, kolom ini membuka halaman Resep dengan kata kuncinya. */
export function KolomCari({ awal = "", onCari }: Props) {
  const router = useRouter();

  function kirim(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const kata = String(new FormData(e.currentTarget).get("cari") ?? "").trim();
    if (onCari) onCari(kata);
    else router.push(kata ? `/resep?cari=${encodeURIComponent(kata)}` : "/resep");
  }

  return (
    <form role="search" onSubmit={kirim} className="flex w-full max-w-xl gap-2 rounded-panel border border-redup bg-white p-1.5 focus-within:border-tombol">
      <label htmlFor="cari" className="sr-only">
        Cari resep atau bahan
      </label>
      <input
        key={awal}
        id="cari"
        name="cari"
        type="search"
        defaultValue={awal}
        placeholder="Contoh: telur"
        autoComplete="off"
        className="min-w-0 flex-1 rounded-tombol px-3 text-base sm:px-4 placeholder:text-redup"
      />
      <button type="submit" className="tombol">
        Cari
      </button>
    </form>
  );
}
