import Link from "next/link";

export default function ProductCard({ product, large = false, elevated = true, imageClassName = "" }) {
  const image = product.image || "https://images.unsplash.com/photo-1518895949257-7621c3c786d7?auto=format&fit=crop&w=900&q=80";
  const href = `/catalog/${product.slug || product.id}`;

  return (
    <Link href={href} className="block h-full">
      <article className={`group flex h-full flex-col overflow-hidden rounded-[32px] bg-white transition duration-500 hover:-translate-y-1 ${elevated ? "shadow-bloom" : "shadow-[0_12px_34px_rgb(46_26_20_/_0.08)]"} ${large ? "md:scale-105" : ""}`}>
      <div className={`${large ? "h-[360px]" : imageClassName || "h-[320px] md:h-[280px]"} relative shrink-0`}>
        <img src={image} alt={product.name} className="h-full w-full object-cover transition duration-700 group-hover:scale-105" />
        <div className="absolute left-4 top-4 rounded-full bg-milk/90 px-4 py-2 text-xs uppercase tracking-[0.16em]">
          {product.category || product.categories?.[0] || "Каталог"}
        </div>
      </div>
      <div className="flex flex-1 flex-col p-6">
        <div className="flex items-start justify-between gap-4">
          <h3 className="gardens min-w-0 text-3xl">{product.name}</h3>
          <span className="shrink-0 rounded-full bg-petal px-4 py-2 text-sm whitespace-nowrap">{product.price.toLocaleString("ru-RU")} ₽</span>
        </div>
        <p className="mt-3 text-sm text-cocoa/60 whitespace-nowrap">
          {[product.mood, product.color, product.size].filter(Boolean).join(" · ") || product.filterOptions?.slice(0, 3).join(" · ")}
        </p>
      </div>
    </article>
    </Link>
  );
}
