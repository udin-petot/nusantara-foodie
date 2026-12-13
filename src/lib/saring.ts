import type { Resep } from "@/data/tipe";

export const BATAS_MENIT = 30;
export const BATAS_BIAYA = 15000;

export type Saringan = {
  cari?: string;
  kategori?: string;
  satuAlat?: boolean;
  cepat?: boolean;
  hemat?: boolean;
};

/** Menyamakan ejaan umum supaya "cabe" menemukan "cabai". */
function rapikan(teks: string): string {
  return teks
    .toLowerCase()
    .replace(/\bcabe\b/g, "cabai")
    .replace(/\b(bombay|bombai)\b/g, "bombai")
    .replace(/\bmie\b/g, "mi")
    .replace(/[^a-z0-9\s]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

export function totalMenit(r: Resep): number {
  return r.menit + (r.tunggu ?? 0);
}

export function saring(semua: Resep[], s: Saringan): Resep[] {
  const kata = rapikan(s.cari ?? "").split(" ").filter(Boolean);
  return semua.filter((r) => {
    if (s.kategori && !r.kategori.includes(s.kategori)) return false;
    if (s.satuAlat && r.alatMasak.length !== 1) return false;
    if (s.cepat && totalMenit(r) > BATAS_MENIT) return false;
    if (s.hemat && (r.biaya === null || r.biaya.perPorsi > BATAS_BIAYA)) return false;
    if (kata.length === 0) return true;
    // Cocok dari awal kata, supaya "ayam" tidak ikut menemukan "bayam".
    const isi = rapikan([r.judul, ...r.bahan.map((b) => b.nama)].join(" ")).split(" ");
    return kata.every((k) => isi.some((i) => i.startsWith(k)));
  });
}

/** Saringan biaya hanya jujur kalau semua resep sudah punya catatan harga. */
export function biayaLengkap(semua: Resep[]): boolean {
  return semua.length > 0 && semua.every((r) => r.biaya !== null);
}

export function tulisMenit(menit: number): string {
  if (menit < 60) return `${menit} menit`;
  const jam = Math.floor(menit / 60);
  const sisa = menit % 60;
  return sisa === 0 ? `${jam} jam` : `${jam} jam ${sisa} menit`;
}
