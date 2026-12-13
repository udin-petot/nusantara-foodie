import type { Metadata } from "next";
import { Suspense } from "react";
import { HalamanResep, TataHalamanResep } from "@/components/HalamanResep";
import { DaftarResep } from "@/components/KartuResep";
import { resep } from "@/data/resep";

export const metadata: Metadata = { title: "Resep" };

export default function Page() {
  return (
    <Suspense
      fallback={
        <TataHalamanResep kolom={<div className="h-15 max-w-xl rounded-panel border border-redup" />}>
          <div className="mt-8">
            <DaftarResep resep={resep} tingkat="h2" />
          </div>
        </TataHalamanResep>
      }
    >
      <HalamanResep />
    </Suspense>
  );
}
