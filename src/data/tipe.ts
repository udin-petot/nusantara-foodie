export type Bahan = {
  id: string;
  jumlah: string;
  nama: string;
  /** Boleh dilewati tanpa merusak masakan. */
  opsional?: boolean;
  /** Pengganti yang disebut di sumber resep, bukan tebakan. */
  pengganti?: string;
};

export type Langkah = {
  judul: string;
  isi: string;
  /** id bahan yang dipakai di langkah ini. Diperiksa oleh tes. */
  pakai: string[];
};

export type Resep = {
  slug: string;
  judul: string;
  ringkasan: string;
  alt: string;
  kategori: string[];
  porsi: string;
  /** Total menit memasak, di luar waktu menunggu. */
  menit: number;
  /** Menit menunggu tanpa memasak, misalnya marinasi. */
  tunggu?: number;
  /** null sampai tim punya catatan harga. Tidak ditampilkan kalau null. */
  biaya: { perPorsi: number; tanggal: string } | null;
  /** Alat yang dipanaskan: wajan, panci, teflon. */
  alatMasak: string[];
  alatLain: string[];
  bahan: Bahan[];
  langkah: Langkah[];
  saran: string[];
  sumber: { nama: string; url?: string }[];
};

export type Kategori = { slug: string; nama: string; foto: string };
