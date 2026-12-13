import type { StaticImageData } from "next/image";
import besarAyamGorengBawangPutih from "@/foto/ayam-goreng-bawang-putih.webp";
import kecilAyamGorengBawangPutih from "@/foto/ayam-goreng-bawang-putih-kecil.webp";
import besarAyamBakarMadu from "@/foto/ayam-bakar-madu.webp";
import kecilAyamBakarMadu from "@/foto/ayam-bakar-madu-kecil.webp";
import besarAyamKecap from "@/foto/ayam-kecap.webp";
import kecilAyamKecap from "@/foto/ayam-kecap-kecil.webp";
import besarNasiGorengTelur from "@/foto/nasi-goreng-telur.webp";
import kecilNasiGorengTelur from "@/foto/nasi-goreng-telur-kecil.webp";
import besarNasiGila from "@/foto/nasi-gila.webp";
import kecilNasiGila from "@/foto/nasi-gila-kecil.webp";
import besarSeblak from "@/foto/seblak.webp";
import kecilSeblak from "@/foto/seblak-kecil.webp";
import besarTelurBalado from "@/foto/telur-balado.webp";
import kecilTelurBalado from "@/foto/telur-balado-kecil.webp";
import besarOrekTempe from "@/foto/orek-tempe.webp";
import kecilOrekTempe from "@/foto/orek-tempe-kecil.webp";
import besarTahuTelur from "@/foto/tahu-telur.webp";
import kecilTahuTelur from "@/foto/tahu-telur-kecil.webp";
import besarSayurBeningBayam from "@/foto/sayur-bening-bayam.webp";
import kecilSayurBeningBayam from "@/foto/sayur-bening-bayam-kecil.webp";

export const foto: Record<string, { besar: StaticImageData; kecil: StaticImageData }> = {
  "ayam-goreng-bawang-putih": { besar: besarAyamGorengBawangPutih, kecil: kecilAyamGorengBawangPutih },
  "ayam-bakar-madu": { besar: besarAyamBakarMadu, kecil: kecilAyamBakarMadu },
  "ayam-kecap": { besar: besarAyamKecap, kecil: kecilAyamKecap },
  "nasi-goreng-telur": { besar: besarNasiGorengTelur, kecil: kecilNasiGorengTelur },
  "nasi-gila": { besar: besarNasiGila, kecil: kecilNasiGila },
  "seblak": { besar: besarSeblak, kecil: kecilSeblak },
  "telur-balado": { besar: besarTelurBalado, kecil: kecilTelurBalado },
  "orek-tempe": { besar: besarOrekTempe, kecil: kecilOrekTempe },
  "tahu-telur": { besar: besarTahuTelur, kecil: kecilTahuTelur },
  "sayur-bening-bayam": { besar: besarSayurBeningBayam, kecil: kecilSayurBeningBayam },
};
