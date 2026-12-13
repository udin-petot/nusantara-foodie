export type Kredit = { pembuat: string; lisensi: string; lisensiUrl: string; url: string };

/** Semua foto dari Wikimedia Commons, dipotong ke rasio 4:3. */
export const kreditFoto: Record<string, Kredit> = {
  "ayam-goreng-bawang-putih": {
    "pembuat": "Irhanz",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Ayam_goreng_kalasan,_sleman.jpg"
  },
  "ayam-bakar-madu": {
    "pembuat": "Dwi Prayoga",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Ayam_Bakar_Lies_Kitchen.jpg"
  },
  "ayam-kecap": {
    "pembuat": "Gunawan Kartapranata",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Ayam_Kecap_4.jpg"
  },
  "nasi-goreng-telur": {
    "pembuat": "Supardisahabu",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Nasi_Goreng_Kampung.jpg"
  },
  "nasi-gila": {
    "pembuat": "Wiwik P",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Nasi_gila.jpg"
  },
  "seblak": {
    "pembuat": "Gunawan Kartapranata",
    "lisensi": "CC BY-SA 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by-sa/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Seblak_2.jpg"
  },
  "telur-balado": {
    "pembuat": "Abdul Hanif Arromy",
    "lisensi": "CC BY 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Telur_Balado_101417.jpg"
  },
  "orek-tempe": {
    "pembuat": "Aqilla Rahmi",
    "lisensi": "CC BY 4.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by/4.0",
    "url": "https://commons.wikimedia.org/wiki/File:Orek_Tempe_Rumahan.jpg"
  },
  "tahu-telur": {
    "pembuat": "Sakurai Midori",
    "lisensi": "CC BY 3.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by/3.0",
    "url": "https://commons.wikimedia.org/wiki/File:Tahu_telor.JPG"
  },
  "sayur-bening-bayam": {
    "pembuat": "Midori",
    "lisensi": "CC BY 3.0",
    "lisensiUrl": "https://creativecommons.org/licenses/by/3.0",
    "url": "https://commons.wikimedia.org/wiki/File:Sayur_bening_bayam_jagung.JPG"
  }
};
