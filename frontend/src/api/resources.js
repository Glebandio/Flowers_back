import { api } from "./client";

export const authApi = {
  login: (payload) => api.post("/api/auth/token/", payload)
};

export const analyticsApi = {
  summary: (days = 30) => api.get(`/api/admin/analytics/?days=${days}`)
};

export const categoryApi = {
  list: () => api.get("/api/admin/catalog/categories/"),
  create: (payload) => api.post("/api/admin/catalog/categories/", payload),
  update: (slug, payload) => api.patch(`/api/admin/catalog/categories/${slug}/`, payload),
  remove: (slug) => api.delete(`/api/admin/catalog/categories/${slug}/`)
};

export const filterGroupApi = {
  list: () => api.get("/api/admin/catalog/filter-groups/"),
  create: (payload) => api.post("/api/admin/catalog/filter-groups/", payload),
  update: (slug, payload) => api.patch(`/api/admin/catalog/filter-groups/${slug}/`, payload),
  remove: (slug) => api.delete(`/api/admin/catalog/filter-groups/${slug}/`)
};

export const filterOptionApi = {
  list: (params = {}) => api.get("/api/admin/catalog/filter-options/", { params }),
  create: (payload) => api.post("/api/admin/catalog/filter-options/", payload),
  update: (id, payload) => api.patch(`/api/admin/catalog/filter-options/${id}/`, payload),
  remove: (id) => api.delete(`/api/admin/catalog/filter-options/${id}/`)
};

export const productApi = {
  list: (params = {}) => api.get("/api/admin/catalog/products/", { params }),
  create: (payload) => api.post("/api/admin/catalog/products/", payload),
  update: (slug, payload) => api.patch(`/api/admin/catalog/products/${slug}/`, payload),
  remove: (slug) => api.delete(`/api/admin/catalog/products/${slug}/`),
  stock: (slug) => api.get(`/api/admin/catalog/products/${slug}/stock/`),
  // Быстрое переключение ручных флагов витрины: { bestseller: true } / { is_new: false }
  setShowcaseFlags: (slug, payload) =>
    api.patch(`/api/admin/catalog/products/${slug}/showcase-flags/`, payload)
};

export const inventoryApi = {
  list: (params = {}) => api.get("/api/admin/catalog/inventory/", { params }),
  create: (payload) => api.post("/api/admin/catalog/inventory/", payload),
  update: (id, payload) => api.patch(`/api/admin/catalog/inventory/${id}/`, payload),
  remove: (id) => api.delete(`/api/admin/catalog/inventory/${id}/`)
};

export const storeApi = {
  list: () => api.get("/api/admin/stores/"),
  create: (payload) => api.post("/api/admin/stores/", payload),
  update: (id, payload) => api.patch(`/api/admin/stores/${id}/`, payload),
  remove: (id) => api.delete(`/api/admin/stores/${id}/`)
};

export const bouquetRequestApi = {
  list: (params = {}) => api.get("/api/admin/bouquet-requests/", { params }),
  update: (id, payload) => api.patch(`/api/admin/bouquet-requests/${id}/`, payload)
};

export const contentApi = {
  pages: () => api.get("/api/admin/content/pages/"),
  updatePage: (slug, payload) => api.patch(`/api/admin/content/pages/${slug}/`, payload),
  promoBlocks: () => api.get("/api/admin/content/promo-blocks/"),
  createPromoBlock: (payload) => api.post("/api/admin/content/promo-blocks/", payload),
  updatePromoBlock: (id, payload) => api.patch(`/api/admin/content/promo-blocks/${id}/`, payload),
  removePromoBlock: (id) => api.delete(`/api/admin/content/promo-blocks/${id}/`),
  advantages: () => api.get("/api/admin/content/advantages/"),
  createAdvantage: (payload) => api.post("/api/admin/content/advantages/", payload),
  updateAdvantage: (id, payload) => api.patch(`/api/admin/content/advantages/${id}/`, payload),
  removeAdvantage: (id) => api.delete(`/api/admin/content/advantages/${id}/`)
};
