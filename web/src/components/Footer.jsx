import Link from "next/link";
import LogoPlaceholder from "./LogoPlaceholder";

export default function Footer() {
  return (
    <footer className="bg-cocoa py-14 text-white">
      <div className="container-x grid gap-10 md:grid-cols-[1.2fr_1fr_1fr]">
        <div>
          <LogoPlaceholder compact />
          <p className="mt-6 max-w-sm text-white/65">
            ИП Агабабян Альберт Грайрович
          </p>
        </div>
        <div>
          <h3 className="mb-4 text-sm uppercase tracking-[0.22em] text-blush">Навигация</h3>
          <div className="grid gap-3 text-white/75">
            <Link href="/catalog">Каталог</Link>
            <Link href="/delivery">Доставка</Link>
            <Link href="/about">О нас</Link>
            <Link href="/privacy">Политика конфиденциальности</Link>
          </div>
        </div>
        <div>
          <h3 className="mb-4 text-sm uppercase tracking-[0.22em] text-blush">Контакты</h3>
          <div className="grid gap-3 text-white/75">
            <span>ул. 8 марта, 142</span>
            <a href="tel:+79126173212">+7 (912) 617-32-12</a>
            <span>ул. Новгородцевой, 15</span>
            <a href="tel:+79527412277">+7 (952) 741-22-77</a>
            <a href="mailto:info@ne-buket-ekb.ru">info@ne-buket-ekb.ru</a>
          </div>
        </div>
      </div>
    </footer>
  );
}
