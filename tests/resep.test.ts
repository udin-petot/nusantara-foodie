import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { kategori } from "../src/data/kategori";
import { kreditFoto } from "../src/data/kredit";
import { resep } from "../src/data/resep";

describe.each(resep)("$slug", (r) => {
  const id = r.bahan.map((b) => b.id);
  const dipakai = new Set(r.langkah.flatMap((l) => l.pakai));

  it("semua bahan di daftar dipakai di langkah", () => {
    expect(id.filter((x) => !dipakai.has(x))).toEqual([]);
  });

  it("semua bahan di langkah ada di daftar", () => {
    expect([...dipakai].filter((x) => !id.includes(x))).toEqual([]);
  });

  it("id bahan tidak ganda dan takarannya terisi", () => {
    expect(new Set(id).size).toBe(id.length);
    for (const b of r.bahan) expect(b.jumlah.trim(), b.nama).not.toBe("");
  });

  it("punya sumber, alat, dan maksimal dua alat masak", () => {
    expect(r.sumber.length).toBeGreaterThan(0);
    expect(r.alatLain.length).toBeGreaterThan(0);
    expect(r.alatMasak.length).toBeGreaterThanOrEqual(1);
    expect(r.alatMasak.length).toBeLessThanOrEqual(2);
  });

  it("kategorinya terdaftar", () => {
    const ada = kategori.map((k) => k.slug);
    expect(r.kategori.length).toBeGreaterThan(0);
    expect(r.kategori.filter((k) => !ada.includes(k))).toEqual([]);
  });

  it("punya dua ukuran foto, teks alternatif, dan kredit", () => {
    expect(existsSync(`src/foto/${r.slug}.webp`)).toBe(true);
    expect(existsSync(`src/foto/${r.slug}-kecil.webp`)).toBe(true);
    expect(r.alt).not.toBe("");
    expect(kreditFoto[r.slug]?.lisensi).toBeTruthy();
  });
});

it("slug tidak ganda", () => {
  expect(new Set(resep.map((r) => r.slug)).size).toBe(resep.length);
});

it("setiap kategori punya isi", () => {
  for (const k of kategori) expect(resep.some((r) => r.kategori.includes(k.slug)), k.nama).toBe(true);
});
