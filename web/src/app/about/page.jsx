import Image from "next/image";
import { getSiteContent } from "@/lib/api";

export default async function AboutPage() {
  const content = await getSiteContent();
  const page = content.pages.about;

  return (
    <div className="bg-milk">
      <section className="container-x grid gap-10 py-16 lg:grid-cols-[0.95fr_1.05fr] lg:items-center">
        <div>
          <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">о нас</p>
          <h1 className="gardens text-6xl leading-none md:text-8xl">{page?.title || "НЕ БУКЕТ - это цветы с интонацией"}</h1>
          <p className="mt-7 text-lg leading-8 text-cocoa/68">
            {page?.body || "Мы делаем композиции, которые не выглядят случайными. Важны оттенок, воздух между цветами, форма упаковки и то, кому этот букет отправится."}
          </p>
        </div>
        <div className="relative h-[620px] overflow-hidden rounded-[44px] shadow-bloom">
          <Image src="https://images.unsplash.com/photo-1520763185298-1b434c919102?auto=format&fit=crop&w=1200&q=80" alt="Флористика" fill className="object-cover" sizes="(max-width: 1024px) 100vw, 50vw" />
        </div>
      </section>
      <section className="bg-white py-16 text-cocoa">
        <div className="container-x grid gap-6 md:grid-cols-3">
          {[
            ["2", "точки продаж с отдельным учетом наличия"],
            ["24/7", "можно оставить заявку на индивидуальный букет"],
            ["100%", "композиций собираются под задачу, а не по привычке"]
          ].map(([number, text]) => (
            <div key={number} className="rounded-[32px] border border-cocoa/15 p-8">
              <div className="gardens text-6xl text-blush">{number}</div>
              <p className="mt-4 text-cocoa/70">{text}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
