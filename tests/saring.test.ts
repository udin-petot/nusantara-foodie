import { describe, expect, it } from "vitest";
import { resep } from "../src/data/resep";
import { biayaLengkap, saring, totalMenit, tulisMenit } from "../src/lib/saring";

const slug = (s: Parameters<typeof saring>[1]) => saring(resep, s).map((r) => r.slug).sort();

describe("saring", () => {
  it("tanpa saringan menampilkan semua", () => {
    expect(saring(resep, {})).toHaveLength(resep.length);
  });

  it('"ayam" hanya menampilkan resep ayam', () => {
    expect(slug({ cari: "ayam" })).toEqual(["ayam-bakar-madu", "ayam-goreng-bawang-putih", "ayam-kecap"]);
  });

  it("mencari lewat nama bahan", () => {
    expect(slug({ cari: "kencur" })).toEqual(["seblak"]);
  });

  it("ejaan cabe dan cabai sama hasilnya", () => {
    expect(slug({ cari: "cabe rawit" })).toEqual(slug({ cari: "cabai rawit" }));
    expect(slug({ cari: "cabe rawit" }).length).toBeGreaterThan(0);
  });

  it("huruf besar dan spasi berlebih diabaikan", () => {
    expect(slug({ cari: "  TELUR   balado " })).toEqual(["telur-balado"]);
  });

  it("kata kunci yang tidak ada menghasilkan kosong", () => {
    expect(slug({ cari: "ublak ublak" })).toEqual([]);
  });

  it("kategori dan saringan digabung", () => {
    expect(slug({ kategori: "ayam", satuAlat: true })).toEqual(["ayam-bakar-madu", "ayam-goreng-bawang-putih"]);
  });

  it("waktu menunggu ikut dihitung di saringan cepat", () => {
    expect(slug({ cepat: true })).not.toContain("ayam-goreng-bawang-putih");
    for (const r of saring(resep, { cepat: true })) expect(totalMenit(r)).toBeLessThanOrEqual(30);
  });

  it("resep tanpa catatan harga tidak lolos saringan hemat", () => {
    for (const r of saring(resep, { hemat: true })) expect(r.biaya).not.toBeNull();
    expect(biayaLengkap(resep)).toBe(resep.every((r) => r.biaya !== null));
  });
});

it("menulis menit dengan jelas", () => {
  expect(tulisMenit(20)).toBe("20 menit");
  expect(tulisMenit(120)).toBe("2 jam");
  expect(tulisMenit(90)).toBe("1 jam 30 menit");
});
