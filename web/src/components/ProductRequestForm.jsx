"use client";

import { Minus, Plus } from "lucide-react";
import { useState } from "react";
import { createBouquetRequest } from "@/lib/api";
import PrivacyConsent from "./PrivacyConsent";

export default function ProductRequestForm({ product }) {
  const isFlower = product.type === "flower";
  const [quantity, setQuantity] = useState(1);
  const [status, setStatus] = useState("idle");
  const [error, setError] = useState("");

  const total = Number(product.price || 0) * quantity;

  async function handleSubmit(event) {
    event.preventDefault();
    setStatus("loading");
    setError("");

    const form = event.currentTarget;
    const data = new FormData(form);
    const payload = new FormData();
    const preferredDate = data.get("preferred_pickup_date");
    const comment = data.get("comment");

    payload.append("product", product.id);
    payload.append("quantity", String(quantity));
    payload.append("customer_name", data.get("customer_name") || "");
    payload.append("phone", data.get("phone") || "");
    payload.append(
      "comment",
      [
        `Товар: ${product.name}`,
        `Количество: ${quantity}`,
        comment ? `Комментарий: ${comment}` : ""
      ].filter(Boolean).join("\n")
    );
    payload.append("budget", String(total));

    if (preferredDate) {
      payload.append("preferred_pickup_at", `${preferredDate}T12:00:00`);
    }

    try {
      await createBouquetRequest(payload);
      form.reset();
      setQuantity(1);
      setStatus("success");
    } catch {
      setError("Не удалось отправить заявку. Попробуйте еще раз.");
      setStatus("error");
    }
  }

  return (
    <form onSubmit={handleSubmit} className="grid gap-4 rounded-[32px] bg-white p-6 text-cocoa shadow-bloom md:p-8">
      <div>
        <p className="mb-2 text-sm uppercase tracking-[0.2em] text-blush">заявка</p>
        <h2 className="gardens text-4xl">Заказать этот товар</h2>
      </div>

      {isFlower && (
        <div className="rounded-3xl bg-petal p-4">
          <span className="text-xs uppercase tracking-[0.18em] text-cocoa/55">Количество цветов</span>
          <div className="mt-3 flex items-center justify-between gap-4">
            <button type="button" className="focus-ring rounded-full bg-white p-3 transition hover:bg-cocoa hover:text-white" onClick={() => setQuantity((value) => Math.max(1, value - 1))} aria-label="Уменьшить количество">
              <Minus size={18} />
            </button>
            <span className="gardens text-5xl">{quantity}</span>
            <button type="button" className="focus-ring rounded-full bg-white p-3 transition hover:bg-cocoa hover:text-white" onClick={() => setQuantity((value) => value + 1)} aria-label="Увеличить количество">
              <Plus size={18} />
            </button>
          </div>
        </div>
      )}

      <div className="grid gap-4 md:grid-cols-2">
        <input name="customer_name" required className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Ваше имя" />
        <input name="phone" required className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Телефон" />
      </div>
      <input name="preferred_pickup_date" type="date" className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" />
      <textarea name="comment" className="focus-ring min-h-28 rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Комментарий к заказу" />

      <div className="flex items-center justify-between rounded-3xl bg-milk px-5 py-4">
        <span className="text-cocoa/60">Итого ориентировочно</span>
        <span className="whitespace-nowrap rounded-full bg-petal px-4 py-2">{total.toLocaleString("ru-RU")} ₽</span>
      </div>

      <PrivacyConsent />

      {status === "success" && <p className="rounded-2xl bg-green-50 px-5 py-3 text-sm text-green-700">Заявка отправлена. Мы скоро свяжемся с вами.</p>}
      {error && <p className="rounded-2xl bg-red-50 px-5 py-3 text-sm text-red-700">{error}</p>}

      <button type="submit" disabled={status === "loading"} className="focus-ring rounded-full bg-cocoa px-7 py-4 text-sm uppercase tracking-[0.18em] text-white transition hover:bg-blush hover:text-cocoa disabled:cursor-not-allowed disabled:opacity-60">
        {status === "loading" ? "Отправляем..." : "Отправить заявку"}
      </button>
    </form>
  );
}
