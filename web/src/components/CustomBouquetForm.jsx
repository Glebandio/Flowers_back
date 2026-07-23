"use client";

import { Upload } from "lucide-react";
import { useState } from "react";
import { createBouquetRequest } from "@/lib/api";
import PrivacyConsent from "./PrivacyConsent";

export default function CustomBouquetForm() {
  const [fileName, setFileName] = useState("");
  const [status, setStatus] = useState("idle");
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setStatus("loading");
    setError("");

    const form = event.currentTarget;
    const rawData = new FormData(form);
    const payload = new FormData();
    const preferredDate = rawData.get("preferred_pickup_date");
    const photo = rawData.get("photo");

    payload.append("customer_name", rawData.get("customer_name") || "");
    payload.append("phone", rawData.get("phone") || "");
    payload.append("comment", rawData.get("comment") || "");

    if (rawData.get("budget")) {
      payload.append("budget", rawData.get("budget"));
    }

    if (preferredDate) {
      payload.append("preferred_pickup_at", `${preferredDate}T12:00:00`);
    }

    if (photo && photo.size) {
      payload.append("photo", photo);
    }

    try {
      await createBouquetRequest(payload);
      form.reset();
      setFileName("");
      setStatus("success");
    } catch {
      setError("Не удалось отправить заявку. Проверьте поля и попробуйте еще раз.");
      setStatus("error");
    }
  }

  return (
    <section className="bg-cocoa py-20 text-white">
      <div className="container-x grid gap-10 lg:grid-cols-[0.9fr_1.1fr] lg:items-center">
        <div>
          <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">индивидуальный заказ</p>
          <h2 className="gardens text-5xl md:text-7xl">Соберем по описанию или фото</h2>
          <p className="mt-6 max-w-xl text-white/70">
            Опишите настроение, повод, бюджет и прикрепите референс. Флорист предложит композицию, которую не хочется называть обычным букетом.
          </p>
        </div>
        <form onSubmit={handleSubmit} className="grid gap-4 rounded-[36px] bg-white p-6 text-cocoa shadow-bloom md:p-8">
          <div className="grid gap-4 md:grid-cols-2">
            <input name="customer_name" required className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Ваше имя" />
            <input name="phone" required className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Телефон" />
          </div>
          <div className="grid gap-4 md:grid-cols-2">
            <input name="budget" type="number" min="0" step="1" className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Бюджет" />
            <input name="preferred_pickup_date" type="date" className="focus-ring rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Дата получения" />
          </div>
          <textarea name="comment" required className="focus-ring min-h-36 rounded-2xl border border-cocoa/15 px-5 py-4" placeholder="Расскажите, какой букет нужен" />
          <label className="focus-ring flex cursor-pointer items-center justify-center gap-3 rounded-2xl border border-dashed border-cocoa/25 bg-petal px-5 py-5 text-center">
            <Upload size={20} />
            <span>{fileName || "Прикрепить фото"}</span>
            <input name="photo" type="file" accept="image/*" className="hidden" onChange={(event) => setFileName(event.target.files?.[0]?.name || "")} />
          </label>
          <PrivacyConsent />
          {status === "success" && <p className="rounded-2xl bg-green-50 px-5 py-3 text-sm text-green-700">Заявка отправлена. Мы скоро свяжемся с вами.</p>}
          {error && <p className="rounded-2xl bg-red-50 px-5 py-3 text-sm text-red-700">{error}</p>}
          <button type="submit" disabled={status === "loading"} className="focus-ring rounded-full bg-cocoa px-7 py-4 text-sm uppercase tracking-[0.18em] text-white transition hover:bg-blush hover:text-cocoa disabled:cursor-not-allowed disabled:opacity-60">
            {status === "loading" ? "Отправляем..." : "Отправить заявку"}
          </button>
        </form>
      </div>
    </section>
  );
}
