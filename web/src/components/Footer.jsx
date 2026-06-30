import Link from "next/link";
import LogoPlaceholder from "./LogoPlaceholder";

export default function Footer() {
  return (
    <footer className="bg-cocoa py-14 text-white">
      <div className="container-x grid gap-10 md:grid-cols-[1.2fr_1fr_1fr]">
        <div>
          <LogoPlaceholder compact />
        </div>
        <div>
          <h3 className="mb-4 text-sm uppercase tracking-[0.22em] text-blush">Навигация</h3>
          <div className="grid gap-3 text-white/75">
            <Link href="/catalog">Каталог</Link>
            <Link href="/delivery">Доставка</Link>
            <Link href="/about">О нас</Link>
          </div>
        </div>
        <div>
          <h3 className="mb-4 text-sm uppercase tracking-[0.22em] text-blush">Контакты</h3>
          <div className="grid gap-3 text-white/75">
            <span>+7 999 000 00 00</span>
            <span>Ежедневно 09:00-21:00</span>
            <span>Две точки в городе</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
