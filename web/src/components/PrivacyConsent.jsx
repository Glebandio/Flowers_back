import Link from "next/link";

export default function PrivacyConsent({ className = "" }) {
  return (
    <label className={`focus-within:outline focus-within:outline-3 focus-within:outline-offset-2 focus-within:outline-blush/50 flex cursor-pointer items-start gap-3 rounded-2xl border border-cocoa/10 bg-milk px-4 py-3 text-sm text-cocoa/70 ${className}`}>
      <input
        name="privacy_policy"
        type="checkbox"
        required
        className="peer sr-only"
      />
      <span className="mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-md border border-cocoa/25 bg-white transition peer-checked:border-blush peer-checked:bg-blush peer-checked:[&>span]:opacity-100">
        <span className="h-2.5 w-2.5 rounded-sm bg-cocoa opacity-0 transition peer-checked:opacity-100" />
      </span>
      <span>
        Я соглашаюсь с{" "}
        <Link href="/privacy" className="text-cocoa underline decoration-blush underline-offset-4 transition hover:text-blush">
          политикой конфиденциальности
        </Link>
      </span>
    </label>
  );
}
