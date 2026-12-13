"use client";

import { useSyncExternalStore } from "react";

// Satu-satunya tempat yang tahu di mana favorit disimpan.
// Kalau nanti ada login, cukup file ini yang diganti.
const KUNCI = "nusantara-foodie:favorit";
const KOSONG: string[] = [];

let mentah: string | null = null;
let cache: string[] = KOSONG;
let cadangan: string | null = null; // dipakai kalau browser memblokir penyimpanan
const pendengar = new Set<() => void>();

function bacaMentah(): string | null {
  try {
    return window.localStorage.getItem(KUNCI) ?? cadangan;
  } catch {
    return cadangan;
  }
}

function baca(): string[] {
  const sekarang = bacaMentah();
  if (sekarang === mentah) return cache;
  mentah = sekarang;
  try {
    const isi: unknown = JSON.parse(sekarang ?? "[]");
    cache = Array.isArray(isi) ? isi.filter((x): x is string => typeof x === "string") : KOSONG;
  } catch {
    cache = KOSONG;
  }
  return cache;
}

function tulis(daftar: string[]) {
  const teks = JSON.stringify(daftar);
  try {
    window.localStorage.setItem(KUNCI, teks);
    cadangan = null;
  } catch {
    cadangan = teks;
  }
  pendengar.forEach((f) => f());
}

function langganan(f: () => void) {
  pendengar.add(f);
  window.addEventListener("storage", f);
  return () => {
    pendengar.delete(f);
    window.removeEventListener("storage", f);
  };
}

/** Yang terbaru disimpan ada di depan. */
export function simpan(slug: string) {
  tulis([slug, ...baca().filter((s) => s !== slug)]);
}

export function hapus(slug: string) {
  tulis(baca().filter((s) => s !== slug));
}

/** Mengembalikan daftar persis seperti sebelum dihapus, termasuk urutannya. */
export function kembalikan(daftar: string[]) {
  tulis(daftar);
}

export function useFavorit(): string[] {
  return useSyncExternalStore(langganan, baca, () => KOSONG);
}
