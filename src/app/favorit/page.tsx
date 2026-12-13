import type { Metadata } from "next";
import { DaftarFavorit } from "@/components/DaftarFavorit";

export const metadata: Metadata = { title: "Favorit" };

export default function Page() {
  return (
    <div className="isi pt-10 md:pt-16">
      <h1 className="text-4xl font-semibold tracking-tight md:text-6xl">Favorit</h1>
      <DaftarFavorit />
    </div>
  );
}
