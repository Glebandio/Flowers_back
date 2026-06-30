"use client";

import { Menu, X } from "lucide-react";
import Link from "next/link";
import { useState } from "react";
import LogoPlaceholder from "./LogoPlaceholder";

const nav = [
  { href: "/", label: "Главная" },
  { href: "/catalog", label: "Каталог" },
  { href: "/delivery", label: "Доставка" },
  { href: "/about", label: "О нас" }
];

export default function Header() {
  const [open, setOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 border-b border-white/10 bg-cocoa">
      <div className="container-x flex h-24 items-center justify-between">
        <LogoPlaceholder />
        <nav className="hidden items-center gap-8 md:flex">
          {nav.map((item) => (
            <Link key={item.href} href={item.href} style={{color: '#fff'}} className="no-underline focus-ring rounded-full text-sm uppercase tracking-[0.18em] text-white/78 transition no-underline hover:text-white">
              {item.label}
            </Link>
          ))}
        </nav>
        <Link href="/catalog" className="focus-ring hidden rounded-full bg-blush px-5 py-3 text-sm uppercase tracking-[0.16em] text-cocoa transition hover:bg-white md:inline-flex">
          Заказать
        </Link>
        <button className="focus-ring rounded-full border border-white/20 p-3 text-white md:hidden" onClick={() => setOpen((value) => !value)} aria-label="Меню">
          {open ? <X size={20} /> : <Menu size={20} />}
        </button>
      </div>
      {open && (
        <div className="container-x pb-5 md:hidden">
          <nav className="grid gap-3 rounded-3xl border border-white/10 bg-white/8 p-4">
            {nav.map((item) => (
              <Link key={item.href} href={item.href} className="rounded-2xl px-4 py-3 text-white/85 transition hover:bg-white/10 hover:text-white" onClick={() => setOpen(false)}>
                {item.label}
              </Link>
            ))}
            <Link href="/catalog" className="rounded-2xl bg-blush px-4 py-3 text-cocoa" onClick={() => setOpen(false)}>
              Заказать
            </Link>
          </nav>
        </div>
      )}
    </header>
  );
}
