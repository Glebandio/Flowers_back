"use client";

import { ArrowRight } from "lucide-react";
import Link from "next/link";
import { Autoplay, EffectFade, Pagination } from "swiper/modules";
import { Swiper, SwiperSlide } from "swiper/react";

export default function HeroSlider({ slides }) {
  const safeSlides = slides?.length ? slides : [];

  if (!safeSlides.length) return null;

  return (
    <section className="relative min-h-[calc(100vh-80px)] overflow-hidden bg-cocoa text-white">
      <Swiper
        modules={[Autoplay, EffectFade, Pagination]}
        effect="fade"
        fadeEffect={{ crossFade: true }}
        loop={safeSlides.length > 1}
        speed={1200}
        autoplay={safeSlides.length > 1 ? { delay: 30000, disableOnInteraction: false } : false}
        pagination={{ clickable: true }}
        className="hero-swiper min-h-[calc(100vh-80px)]"
      >
        {safeSlides.map((slide, index) => (
          <SwiperSlide key={slide.id || `${slide.title}-${index}`}>
            <div className="relative min-h-[calc(100vh-80px)] overflow-hidden">
              <img src={slide.image_url || slide.image} alt={slide.title} className="absolute inset-0 h-full w-full object-cover opacity-70" />
              <div className="absolute inset-0 bg-gradient-to-r from-cocoa via-cocoa/70 to-cocoa/10" />
              <div className="container-x relative flex min-h-[calc(100vh-80px)] items-center py-16">
                <div className="max-w-3xl">
                  <p className="mb-5 text-sm uppercase tracking-[0.32em] text-blush">flower atelier</p>
                  <h1 className="gardens text-6xl leading-none md:text-8xl">{slide.title}</h1>
                  <p className="mt-7 max-w-xl text-lg text-white/80 md:text-2xl">{slide.subtitle}</p>
                  <Link href={slide.button_url || "/catalog"} className="focus-ring mt-9 inline-flex items-center gap-3 rounded-full bg-blush px-7 py-4 text-sm uppercase tracking-[0.18em] text-cocoa transition hover:bg-white">
                    {slide.button_text || "В каталог"} <ArrowRight size={18} />
                  </Link>
                </div>
              </div>
            </div>
          </SwiperSlide>
        ))}
      </Swiper>
    </section>
  );
}
