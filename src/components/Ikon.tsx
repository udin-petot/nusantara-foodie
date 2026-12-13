import type { ReactNode } from "react";

const bentuk = {
  hati: <path d="M12 20.5s-7.5-4.6-9.3-9.2C1.4 7.9 3.5 4.5 7 4.5c2.1 0 3.9 1.1 5 3 1.1-1.9 2.9-3 5-3 3.5 0 5.6 3.4 4.3 6.8C19.5 15.9 12 20.5 12 20.5Z" />,
  jam: <><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>,
  wajan: <><path d="M3 11h12a6 6 0 0 1-12 0Z" /><path d="M15 12h6" /></>,
  porsi: <><circle cx="12" cy="12" r="9" /><circle cx="12" cy="12" r="5" /></>,
  cetak: <><path d="M7 9V4h10v5" /><rect x="3" y="9" width="18" height="8" rx="2" /><path d="M7 14h10v6H7z" /></>,
  bagikan: <><path d="M12 15V4" /><path d="m8 8 4-4 4 4" /><path d="M5 12v7h14v-7" /></>,
  cari: <><circle cx="11" cy="11" r="6" /><path d="m20 20-4.5-4.5" /></>,
  menu: <><path d="M4 7h16" /><path d="M4 12h16" /><path d="M4 17h16" /></>,
  tutup: <><path d="m6 6 12 12" /><path d="m18 6-12 12" /></>,
} satisfies Record<string, ReactNode>;

export function Ikon({ nama, isi = false, className = "size-5" }: { nama: keyof typeof bentuk; isi?: boolean; className?: string }) {
  return (
    <svg
      viewBox="0 0 24 24"
      className={`shrink-0 ${className}`}
      fill={isi ? "currentColor" : "none"}
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      {bentuk[nama]}
    </svg>
  );
}
