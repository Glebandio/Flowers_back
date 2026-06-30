import { Clock, CreditCard, MapPin, Truck } from "lucide-react";
import { getSiteContent } from "@/lib/api";

const steps = [
  { icon: MapPin, title: "Выбор точки", text: "Можно забрать заказ из удобной точки или оформить доставку." },
  { icon: Clock, title: "Сборка ко времени", text: "Согласуем интервал и подготовим композицию перед передачей." },
  { icon: Truck, title: "Аккуратная доставка", text: "Передаем букет в воде и упаковке, которая держит форму." },
  { icon: CreditCard, title: "Оплата", text: "Онлайн или при получении, если заказ оформлен заранее." }
];

export default async function DeliveryPage() {
  const content = await getSiteContent();
  const page = content.pages.delivery;

  return (
    <div className="bg-milk py-16">
      <div className="container-x">
        <section className="rounded-[44px] bg-cocoa p-8 text-white md:p-14">
          <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">доставка</p>
          <h1 className="gardens text-6xl md:text-8xl">{page?.title || "Привезем красиво и вовремя"}</h1>
          <p className="mt-6 max-w-2xl text-white/72">
            {page?.body || "Доставка работает ежедневно. Для индивидуальных букетов лучше оставить заявку заранее, чтобы флорист успел подобрать цветы."}
          </p>
        </section>
        <section className="mt-10 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
          {steps.map(({ icon: Icon, title, text }) => (
            <article key={title} className="rounded-[32px] bg-white p-7 shadow-bloom">
              <Icon className="mb-6 text-blush" size={34} />
              <h2 className="gardens text-3xl">{title}</h2>
              <p className="mt-4 text-cocoa/62">{text}</p>
            </article>
          ))}
        </section>
        <section className="mt-10 rounded-[36px] border border-cocoa/10 bg-petal p-8 md:p-12">
          <h2 className="gardens text-5xl">Условия</h2>
          <div className="mt-6 grid gap-4 text-cocoa/70 md:grid-cols-3">
            <p>Самовывоз доступен из двух точек после подтверждения заказа.</p>
            <p>Доставка по городу рассчитывается по адресу и времени.</p>
            <p>Перед отправкой можем прислать фото готовой композиции.</p>
          </div>
        </section>
      </div>
    </div>
  );
}
