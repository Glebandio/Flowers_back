import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft } from "lucide-react";
import ProductRequestForm from "@/components/ProductRequestForm";
import { getProduct } from "@/lib/api";

export default async function ProductDetailPage({ params }) {
  const product = await getProduct(params.slug);

  if (!product) {
    notFound();
  }

  return (
    <div className="bg-milk py-10 md:py-16">
      <div className="container-x">
        <Link href="/catalog" className="focus-ring mb-8 inline-flex items-center gap-2 rounded-full border border-cocoa/15 bg-white px-5 py-3 text-sm uppercase tracking-[0.16em] text-cocoa transition hover:bg-cocoa hover:text-white">
          <ArrowLeft size={18} />
          В каталог
        </Link>

        <div className="grid gap-8 lg:grid-cols-[1.05fr_0.95fr] lg:items-start">
          <section className="overflow-hidden rounded-[40px] bg-white shadow-bloom">
            <div className="relative h-[460px] md:h-[640px]">
              <img src={product.image || "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?auto=format&fit=crop&w=1200&q=80"} alt={product.name} className="h-full w-full object-cover" />
              <div className="absolute left-5 top-5 rounded-full bg-milk/90 px-4 py-2 text-xs uppercase tracking-[0.16em] text-cocoa">
                {product.category}
              </div>
            </div>
          </section>

          <section className="grid gap-6">
            <div className="rounded-[36px] bg-cocoa p-7 text-white md:p-9">
              <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">
                {product.type === "flower" ? "цветы поштучно" : product.type === "bouquet" ? "букет" : "товар"}
              </p>
              <h1 className="gardens text-6xl leading-none md:text-7xl">{product.name}</h1>
              <p className="mt-6 text-white/70">{product.description || "Композиция из каталога НЕ БУКЕТ. Оставьте заявку, и флорист уточнит детали заказа."}</p>
              <div className="mt-7 flex flex-wrap gap-3">
                {(product.categories?.length ? product.categories : [product.category]).map((category) => (
                  <span key={category} className="rounded-full border border-white/15 px-4 py-2 text-sm text-white/80">{category}</span>
                ))}
              </div>
              <div className="mt-8 inline-flex rounded-full bg-blush px-5 py-3 text-cocoa">
                <span className="whitespace-nowrap">{product.price.toLocaleString("ru-RU")} ₽</span>
              </div>
            </div>

            <ProductRequestForm product={product} />
          </section>
        </div>
      </div>
    </div>
  );
}
