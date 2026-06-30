import CustomBouquetForm from "@/components/CustomBouquetForm";
import FeatureSlider from "@/components/FeatureSlider";
import HeroSlider from "@/components/HeroSlider";
import { getProducts, getSiteContent } from "@/lib/api";

export default async function HomePage() {
  const [siteContent, products] = await Promise.all([getSiteContent(), getProducts()]);
  const homePage = siteContent.pages.home;
  const heroSlides = siteContent.promoBlocks.filter((block) => block.placement === "hero");
  const fullBanner = siteContent.promoBlocks.find((block) => block.placement === "full_width");
  const catalogProducts = products.filter((product) => product.categories?.length > 0);
  const bestsellers = catalogProducts.filter((product) => product.bestseller);
  const novelties = catalogProducts.filter((product) => product.isNew);

  return (
    <>
      <HeroSlider slides={heroSlides} />
      <FeatureSlider title="Бестселлеры" subtitle="чаще всего выбирают" items={bestsellers} />
      <section className="relative min-h-screen overflow-hidden bg-cocoa text-white">
        <img
          src={fullBanner?.image_url || "https://images.unsplash.com/photo-1455659817273-f96807779a8a?auto=format&fit=crop&w=1800&q=80"}
          alt="Цветочный баннер"
          className="absolute inset-0 h-full w-full object-cover opacity-75"
        />
        <div className="absolute inset-0 bg-cocoa/45" />
        <div className="container-x relative flex min-h-screen items-center">
          <div className="max-w-3xl">
            <p className="mb-5 text-sm uppercase tracking-[0.28em] text-blush">не просто цветы</p>
            <h2 className="gardens text-6xl leading-none md:text-8xl">{fullBanner?.title || homePage?.title || "Каждая композиция звучит по-своему"}</h2>
            <p className="mt-7 max-w-xl text-xl text-white/78">
              {fullBanner?.subtitle || homePage?.body || "Мы любим смелые формы, глубокие оттенки и букеты, которые выглядят собранными для конкретного человека."}
            </p>
          </div>
        </div>
      </section>
      <FeatureSlider title="Новинки" subtitle="свежие поступления" items={novelties} />
      <CustomBouquetForm />
      <section className="bg-milk py-20">
        <div className="container-x">
          <div className="mb-10 max-w-2xl">
            <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">наши преимущества</p>
            <h2 className="gardens text-5xl md:text-7xl">Что видно только при наведении</h2>
          </div>
          <div className="grid gap-5 md:grid-cols-3">
            {siteContent.advantages.map((item) => (
              <article key={item.title} className="group relative h-[440px] overflow-hidden rounded-[36px] bg-cocoa shadow-bloom">
                <img src={item.image_url || item.image} alt={item.title} className="h-full w-full object-cover transition duration-700 group-hover:scale-105" />
                <div className="absolute inset-0 bg-gradient-to-t from-cocoa via-cocoa/20 to-transparent opacity-70" />
                <div className="absolute inset-x-0 bottom-0 translate-y-14 p-7 text-white transition duration-500 group-hover:translate-y-0">
                  <h3 className="gardens text-4xl">{item.title}</h3>
                  <p className="mt-4 text-white/75 opacity-0 transition duration-500 group-hover:opacity-100">{item.text}</p>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
