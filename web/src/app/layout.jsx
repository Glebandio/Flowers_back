import "swiper/css";
import "swiper/css/effect-fade";
import "swiper/css/navigation";
import "swiper/css/pagination";
import "./globals.css";
import AnalyticsTracker from "@/components/AnalyticsTracker";
import Header from "@/components/Header";
import Footer from "@/components/Footer";

export const metadata = {
  title: "НЕ БУКЕТ",
  description: "Цветы, букеты и индивидуальные композиции с характером."
};

export default function RootLayout({ children }) {
  return (
    <html lang="ru">
      <body>
        <AnalyticsTracker />
        <Header />
        <main>{children}</main>
        <Footer />
      </body>
    </html>
  );
}
