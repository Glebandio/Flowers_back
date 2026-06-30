"use client";

import { Check, ChevronDown, SlidersHorizontal, X } from "lucide-react";
import { useEffect, useMemo, useState } from "react";
import ProductCard from "@/components/ProductCard";
import { categories as fallbackCategories, products as fallbackProducts } from "@/lib/data";
import { getProducts } from "@/lib/api";

const typeOptions = [
  { value: "bouquet", label: "Букеты" },
  { value: "flower", label: "Цветы поштучно" },
  { value: "other", label: "Другое" }
];

const initialFilters = {
  search: "",
  type: "",
  category: "",
  minPrice: "",
  maxPrice: "",
  onlyBestsellers: false,
  onlyNew: false,
  sort: "popular"
};

export default function CatalogPage() {
  const [filters, setFilters] = useState(initialFilters);
  const [products, setProducts] = useState(fallbackProducts);

  useEffect(() => {
    getProducts().then((apiProducts) => {
      setProducts(apiProducts);
    });
  }, []);

  const setFilter = (key, value) => setFilters((current) => ({ ...current, [key]: value }));
  const activeCategories = Array.from(new Set(products.flatMap((product) => product.categories?.length ? product.categories : [product.category]).filter(Boolean)));
  const categoryOptions = (activeCategories.length ? activeCategories : fallbackCategories).map((value) => ({ value, label: value }));

  const filtered = useMemo(() => {
    const result = products.filter((product) => {
      const price = Number(product.price);
      return (
        (!filters.search || product.name.toLowerCase().includes(filters.search.toLowerCase())) &&
        (!filters.type || product.type === filters.type) &&
        (!filters.category || product.category === filters.category || product.categories?.includes(filters.category)) &&
        (!filters.minPrice || price >= Number(filters.minPrice)) &&
        (!filters.maxPrice || price <= Number(filters.maxPrice)) &&
        (!filters.onlyBestsellers || product.bestseller) &&
        (!filters.onlyNew || product.isNew)
      );
    });

    if (filters.sort === "price_asc") return result.sort((a, b) => a.price - b.price);
    if (filters.sort === "price_desc") return result.sort((a, b) => b.price - a.price);
    if (filters.sort === "new") return result.sort((a, b) => Number(b.isNew) - Number(a.isNew));
    return result.sort((a, b) => Number(b.bestseller) - Number(a.bestseller));
  }, [filters, products]);

  return (
    <div className="soft-grid bg-milk py-12 md:py-16">
      <div className="container-x">
        <div className="mb-10 rounded-[40px] bg-cocoa p-8 text-white md:p-12">
          <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">каталог</p>
          <h1 className="gardens text-6xl md:text-8xl">Выберите свой НЕ БУКЕТ</h1>
          <p className="mt-5 max-w-2xl text-white/72">
            Фильтруйте каталог по категориям, типу, цене, новинкам и хитам продаж.
          </p>
        </div>

        <div className="grid gap-8 lg:grid-cols-[320px_1fr]">
          <aside className="h-fit rounded-[32px] bg-white p-6 shadow-bloom">
            <div className="mb-6 flex items-center justify-between">
              <div className="flex items-center gap-2">
                <SlidersHorizontal size={20} />
                <h2 className="text-lg font-semibold">Категории</h2>
              </div>
              <button className="focus-ring rounded-full p-2 text-cocoa/60 hover:bg-petal" onClick={() => setFilters(initialFilters)} aria-label="Сбросить">
                <X size={18} />
              </button>
            </div>
            <div className="grid gap-4">
              <input className="focus-ring rounded-2xl border border-cocoa/15 px-4 py-3" placeholder="Поиск" value={filters.search} onChange={(event) => setFilter("search", event.target.value)} />
              <FilterSelect label="Категория" value={filters.category} options={categoryOptions} onChange={(value) => setFilter("category", value)} />
              <FilterSelect label="Тип товара" value={filters.type} options={typeOptions} onChange={(value) => setFilter("type", value)} />
              <div className="grid grid-cols-2 gap-3">
                <input className="focus-ring rounded-2xl border border-cocoa/15 px-4 py-3" placeholder="Цена от" value={filters.minPrice} onChange={(event) => setFilter("minPrice", event.target.value)} />
                <input className="focus-ring rounded-2xl border border-cocoa/15 px-4 py-3" placeholder="до" value={filters.maxPrice} onChange={(event) => setFilter("maxPrice", event.target.value)} />
              </div>
              <label className="flex items-center gap-3 rounded-2xl bg-petal px-4 py-3">
                <input type="checkbox" checked={filters.onlyBestsellers} onChange={(event) => setFilter("onlyBestsellers", event.target.checked)} />
                Только бестселлеры
              </label>
              <label className="flex items-center gap-3 rounded-2xl bg-petal px-4 py-3">
                <input type="checkbox" checked={filters.onlyNew} onChange={(event) => setFilter("onlyNew", event.target.checked)} />
                Только новинки
              </label>
            </div>
          </aside>

          <section>
            <div className="mb-5 flex flex-col justify-between gap-4 rounded-[28px] bg-white p-5 shadow-bloom md:flex-row md:items-center">
              <p className="text-cocoa/65">Найдено: {filtered.length}</p>
              <FilterSelect
                compact
                label="Сортировка"
                value={filters.sort}
                options={[
                  { value: "popular", label: "Сначала популярные" },
                  { value: "new", label: "Сначала новинки" },
                  { value: "price_asc", label: "Цена по возрастанию" },
                  { value: "price_desc", label: "Цена по убыванию" }
                ]}
                onChange={(value) => setFilter("sort", value)}
              />
            </div>
            <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-3">
              {filtered.map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}

function FilterSelect({ label, value, options, onChange, compact = false }) {
  const [open, setOpen] = useState(false);
  const selected = options.find((option) => option.value === value);

  return (
    <div className={`relative grid gap-2 ${compact ? "min-w-64" : ""}`}>
      <span className="text-xs uppercase tracking-[0.18em] text-cocoa/50">{label}</span>
      <button
        type="button"
        className="focus-ring flex w-full items-center justify-between rounded-2xl border border-cocoa/15 bg-white px-4 py-3 text-left text-cocoa shadow-sm transition hover:border-blush"
        onClick={() => setOpen((value) => !value)}
      >
        <span>{selected?.label || "Все"}</span>
        <ChevronDown size={18} className={`transition ${open ? "rotate-180" : ""}`} />
      </button>
      {open && (
        <div className="absolute left-0 right-0 top-full z-20 mt-2 overflow-hidden rounded-3xl border border-cocoa/10 bg-white p-2 shadow-bloom">
          <button
            type="button"
            className="flex w-full items-center justify-between rounded-2xl px-4 py-3 text-left text-cocoa/70 transition hover:bg-petal"
            onClick={() => {
              onChange("");
              setOpen(false);
            }}
          >
            Все {!value && <Check size={16} />}
          </button>
          {options.map((option) => (
            <button
              key={option.value}
              type="button"
              className="flex w-full items-center justify-between rounded-2xl px-4 py-3 text-left text-cocoa transition hover:bg-petal"
              onClick={() => {
                onChange(option.value);
                setOpen(false);
              }}
            >
              {option.label}
              {value === option.value && <Check size={16} />}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
