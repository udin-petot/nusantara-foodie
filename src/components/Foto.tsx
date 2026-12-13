import { foto } from "@/data/foto";

type Props = { slug: string; alt: string; sizes: string; className?: string; utama?: boolean };

/** GitHub Pages tidak bisa mengecilkan gambar, jadi dua ukurannya disiapkan di repo. */
export function Foto({ slug, alt, sizes, className = "", utama = false }: Props) {
  const { besar, kecil } = foto[slug];
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      src={besar.src}
      srcSet={`${kecil.src} ${kecil.width}w, ${besar.src} ${besar.width}w`}
      sizes={sizes}
      width={besar.width}
      height={besar.height}
      alt={alt}
      loading={utama ? "eager" : "lazy"}
      fetchPriority={utama ? "high" : "auto"}
      className={`object-cover ${className}`}
    />
  );
}
