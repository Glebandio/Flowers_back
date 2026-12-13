import { advantages as fallbackAdvantages, heroSlides, products as fallbackProducts } from "./data";

const configuredPublicBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";
const serverBaseUrl = process.env.INTERNAL_API_BASE_URL || configuredPublicBaseUrl;

function publicBaseUrl() {
  if (typeof window !== "undefined") {
    if (window.location.hostname === "localhost" || window.location.hostname === "127.0.0.1") {
      return `${window.location.protocol}//${window.location.hostname}:8000`;
    }
    return configuredPublicBaseUrl;
  }
  return configuredPublicBaseUrl;
}

function baseUrl() {
  return typeof window === "undefined" ? serverBaseUrl : publicBaseUrl();
}

export function mediaUrl(value) {
  if (!value) return "";
  if (value.startsWith("/") && !value.startsWith("/media/")) return value;
  if (value.startsWith("media/")) return `${publicBaseUrl()}/${value}`;
  if (value.startsWith("http://localhost:8000")) {
    return value.replace("http://localhost:8000", publicBaseUrl());
  }
  if (value.startsWith("http://127.0.0.1:8000")) {
    return value.replace("http://127.0.0.1:8000", publicBaseUrl());
  }
  if (value.startsWith("http://api:8000")) {
    return value.replace("http://api:8000", publicBaseUrl());
  }
  if (value.startsWith("https://api:8000")) {
    return value.replace("https://api:8000", publicBaseUrl());
  }
  if (value.startsWith("http")) return value;
  return `${publicBaseUrl()}${value}`;
}

async function getJson(path) {
  const response = await fetch(`${baseUrl()}${path}`, { cache: "no-store" });
  if (!response.ok) throw new Error(`API ${path} failed`);
  return response.json();
}

export async function getSiteContent() {
  try {
    const data = await getJson("/api/user/site-content/");
    let heroIndex = 0;
    return {
      pages: Object.fromEntries((data.pages || []).map((page) => [page.slug, page])),
      promoBlocks: (data.promo_blocks || []).map((block) => {
        const fallbackHeroImage = block.placement === "hero" ? heroSlides[heroIndex++]?.image : "";
        return {
          ...block,
          image_url: mediaUrl(fallbackHeroImage || block.image_url)
        };
      }),
      advantages: data.advantages?.length
        ? data.advantages.map((advantage) => ({
            ...advantage,
            image_url: mediaUrl(advantage.image_url)
          }))
        : fallbackAdvantages
    };
  } catch {
    return {
      pages: {},
      promoBlocks: heroSlides.map((slide, index) => ({
        id: index,
        placement: "hero",
        title: slide.title,
        subtitle: slide.subtitle,
        button_text: "В каталог",
        button_url: "/catalog",
        image_url: slide.image
      })),
      advantages: fallbackAdvantages
    };
  }
}

export async function getProducts() {
  try {
    const data = await getJson("/api/user/catalog/products/");
    if (!data.length) return fallbackProducts;
    return data.map(normalizeProduct);
  } catch {
    return fallbackProducts;
  }
}

function normalizeProduct(product) {
  return {
    ...product,
    id: product.id,
    name: product.name,
    type: product.product_type || product.type,
    category: product.category_names?.[0] || product.category_name || product.category || "Каталог",
    categories: product.category_names || product.categories || [],
    filterOptions: product.category_names || product.filterOptions || [],
    mood: product.mood || "",
    color: product.color || "",
    size: product.size || "",
    occasion: product.occasion || "",
    price: Number(product.price),
    bestseller: product.bestseller,
    isNew: product.is_new ?? product.isNew,
    image: mediaUrl(product.image_url || product.external_image_url || product.image)
  };
}

export async function getProduct(slug) {
  try {
    const product = await getJson(`/api/user/catalog/products/${slug}/`);
    return normalizeProduct(product);
  } catch {
    const product = fallbackProducts.find((item) => String(item.id) === String(slug) || item.slug === slug);
    return product ? normalizeProduct(product) : null;
  }
}

export async function getFilterGroups() {
  return [];
}

export async function createBouquetRequest(formData) {
  const response = await fetch(`${publicBaseUrl()}/api/user/bouquet-requests/`, {
    method: "POST",
    body: formData
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(errorText || "Bouquet request failed");
  }

  return response.json();
}
