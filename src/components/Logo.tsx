import Link from "next/link";

export function Logo() {
  return (
    <Link href="/" className="inline-flex min-h-11 items-center font-logo text-lg whitespace-nowrap min-[375px]:text-xl text-tombol sm:text-2xl">
      <span>
        Nusantara Foodie<span className="text-aksen" aria-hidden="true">.</span>
      </span>
    </Link>
  );
}
