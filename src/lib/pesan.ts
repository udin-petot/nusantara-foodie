"use client";

import { useSyncExternalStore } from "react";

export type Pesan = {
  id: number;
  teks: string;
  aksi?: { label: string; href?: string; jalankan?: () => void };
};

let pesan: Pesan | null = null;
let nomor = 0;
let waktu: ReturnType<typeof setTimeout> | undefined;
const pendengar = new Set<() => void>();

function ubah(baru: Pesan | null) {
  pesan = baru;
  pendengar.forEach((f) => f());
}

export function tampilkanPesan(isi: Omit<Pesan, "id">) {
  clearTimeout(waktu);
  ubah({ ...isi, id: ++nomor });
  waktu = setTimeout(() => ubah(null), 8000);
}

export function tutupPesan() {
  clearTimeout(waktu);
  ubah(null);
}

export function usePesan(): Pesan | null {
  return useSyncExternalStore(
    (f) => {
      pendengar.add(f);
      return () => pendengar.delete(f);
    },
    () => pesan,
    () => null,
  );
}
