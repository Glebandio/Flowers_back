"use client";

import { ArrowLeft, ArrowRight } from "lucide-react";
import { Autoplay, Navigation } from "swiper/modules";
import { Swiper, SwiperSlide } from "swiper/react";
import ProductCard from "./ProductCard";

export default function FeatureSlider({ title, subtitle, items }) {
  if (!items.length) return null;
  const sliderId = title.toLowerCase().replace(/\s+/g, "-");

  return (
    <section className="py-20">
      <div className="container-x">
        <div className="mb-10 flex flex-col justify-between gap-5 md:flex-row md:items-end">
          <div>
            <p className="mb-3 text-sm uppercase tracking-[0.24em] text-blush">{subtitle}</p>
            <h2 className="gardens text-5xl md:text-7xl">{title}</h2>
          </div>
          <div className="flex gap-3">
            <button className={`${sliderId}-prev focus-ring rounded-full border border-cocoa/20 p-4 transition hover:bg-cocoa hover:text-white`} aria-label="Назад">
              <ArrowLeft size={20} />
            </button>
            <button className={`${sliderId}-next focus-ring rounded-full border border-cocoa/20 p-4 transition hover:bg-cocoa hover:text-white`} aria-label="Вперед">
              <ArrowRight size={20} />
            </button>
          </div>
        </div>
        <Swiper
          modules={[Autoplay, Navigation]}
          loop={items.length > 4}
          rewind={items.length > 1 && items.length <= 4}
          speed={900}
          spaceBetween={16}
          slidesPerView={1}
          autoplay={items.length > 1 ? { delay: 30000, disableOnInteraction: false } : false}
          navigation={{ nextEl: `.${sliderId}-next`, prevEl: `.${sliderId}-prev` }}
          breakpoints={{
            768: { slidesPerView: 2, spaceBetween: 18 },
            1180: { slidesPerView: 4, spaceBetween: 24 }
          }}
          className="feature-swiper"
        >
          {items.map((product) => (
            <SwiperSlide key={product.id} className="h-auto pb-8 pt-5">
              <ProductCard product={product} elevated={false} imageClassName="h-[360px] md:h-[300px]" />
            </SwiperSlide>
          ))}
        </Swiper>
      </div>
    </section>
  );
}
