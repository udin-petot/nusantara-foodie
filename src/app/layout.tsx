import type { Metadata } from "next";
import { Inter, Lobster } from "next/font/google";
import { Footer } from "@/components/Footer";
import { Navbar } from "@/components/Navbar";
import { PesanBawah } from "@/components/PesanBawah";
import "./globals.css";

const inter = Inter({ variable: "--font-inter", subsets: ["latin"] });
const lobster = Lobster({ variable: "--font-lobster", weight: "400", subsets: ["latin"] });

export const metadata: Metadata = {
  title: { default: "Nusantara Foodie: masak enak di kosan", template: "%s | Nusantara Foodie" },
  description: "Resep masakan Indonesia dengan takaran jelas dan alat seadanya.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="id" className={`${inter.variable} ${lobster.variable} antialiased`} data-scroll-behavior="smooth">
      <body className="flex min-h-dvh flex-col">
        <a href="#isi" className="sr-only z-50 bg-white p-3 focus:not-sr-only focus:absolute">
          Langsung ke isi
        </a>
        <Navbar />
        <main id="isi" className="flex-1">
          {children}
        </main>
        <Footer />
        <PesanBawah />
      </body>
    </html>
  );
}
