export const metadata = {
  title: "Политика конфиденциальности | НЕ БУКЕТ",
  description: "Политика обработки персональных данных НЕ БУКЕТ."
};

export default function PrivacyPage() {
  return (
    <div className="bg-milk py-12 md:py-16">
      <article className="container-x max-w-4xl rounded-[36px] bg-white p-7 text-cocoa shadow-bloom md:p-12">
        <p className="mb-4 text-sm uppercase tracking-[0.24em] text-blush">документы</p>
        <h1 className="gardens text-5xl leading-none md:text-7xl">Политика конфиденциальности</h1>

        <div className="mt-8 grid gap-6 leading-7 text-cocoa/72">
          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">1. Общие положения</h2>
            <p>
              Настоящая политика описывает порядок обработки персональных данных пользователей сайта НЕ БУКЕТ. Оператор персональных данных: ИП Агабабян Альберт Грайрович.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">2. Какие данные обрабатываются</h2>
            <p>
              Мы можем обрабатывать имя, номер телефона, адрес электронной почты, комментарии к заказу, дату получения заказа, прикрепленные пользователем изображения, а также технические данные посещения сайта.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">3. Цели обработки</h2>
            <p>
              Данные используются для приема и обработки заявок, обратной связи с клиентом, подготовки индивидуальных букетов, улучшения работы сайта и анализа посещаемости.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">4. Передача данных</h2>
            <p>
              Персональные данные не передаются третьим лицам, за исключением случаев, когда это необходимо для исполнения заказа, требуется законом или осуществляется с согласия пользователя.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">5. Хранение и защита</h2>
            <p>
              Мы принимаем разумные организационные и технические меры для защиты данных от неправомерного доступа, изменения, раскрытия или уничтожения.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">6. Права пользователя</h2>
            <p>
              Пользователь может запросить уточнение, блокирование или удаление своих персональных данных, направив обращение на почту info@ne-buket-ekb.ru.
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-lg font-semibold text-cocoa">7. Контакты</h2>
            <p>
              Адреса магазинов: ул. 8 марта, 142; ул. Новгородцевой, 15. Электронная почта: info@ne-buket-ekb.ru.
            </p>
          </section>
        </div>
      </article>
    </div>
  );
}
