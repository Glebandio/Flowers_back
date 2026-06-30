import Link from "next/link";

export default function LogoPlaceholder({ compact = false }) {
  return (
    <Link href="/" className="focus-ring inline-flex items-center rounded-full">
      <img
        src="/logo.jpg"
        alt="НЕ БУКЕТ"
        className={`${compact ? "h-14 w-auto" : "h-16 w-auto md:h-[70px]"} object-contain`}
      />
    </Link>
  );
}
