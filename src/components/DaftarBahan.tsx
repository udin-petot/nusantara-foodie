import type { Bahan } from "@/data/tipe";

export function DaftarBahan({ bahan }: { bahan: Bahan[] }) {
  return (
    <>
      <ul className="divide-y divide-garis">
        {bahan.map((b) => (
          <li key={b.id} className="grid grid-cols-[6.5rem_1fr] gap-x-3 py-2">
            <span className="font-semibold">{b.jumlah}</span>
            <span>
              {b.nama}
              {b.opsional && <span className="text-redup"> (boleh dilewati)</span>}
              {b.pengganti && <span className="block text-redup">Nggak punya? Pakai {b.pengganti}.</span>}
            </span>
          </li>
        ))}
      </ul>
      <p className="mt-3 text-redup">1 sdm = 15 ml. 1 sdt = 5 ml.</p>
    </>
  );
}
