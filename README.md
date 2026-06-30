# Flowers Back

Django REST API для цветочного магазина: каталог цветов, букетов и других товаров, учет остатков по двум точкам, заявки на индивидуальные букеты с фото, JWT Bearer авторизация и базовая аналитика.

## Запуск через Docker

```bash
docker compose up --build
```

API будет доступно на `http://localhost:8000/`.

React админка будет доступна на `http://localhost:3000/`.

Клиентский сайт НЕ БУКЕТ будет доступен на `http://localhost:3001/`.

Создать администратора:

```bash
docker compose run --rm api python manage.py createsuperuser
```

В поле `Username` укажите номер телефона администратора, например `+79990000000`. React админка использует это поле как `phone`.

Django admin:

```text
http://localhost:8000/django-admin/
```

Swagger:

```text
http://localhost:8000/api/docs/
```

## React админка

Административная панель находится в `frontend/` и собирается отдельным Docker-контейнером.

```bash
docker compose up --build
```

Адрес:

```text
http://localhost:3000/
```

Вход выполняется по телефону и паролю пользователя с `is_staff=True`.

В админке доступны:

- аналитика с графиками по визитам, просмотрам и остаткам;
- управление товарами: цветы поштучно, букеты, другие товары;
- управление категориями;
- привязка товара сразу к нескольким категориям;
- флаги товара `Бестселлер` и `Новинка` для слайдеров сайта;
- управление контентом страниц, главным слайдером, полноэкранным баннером и преимуществами;
- учет остатков по каждой точке отдельно;
- просмотр всех остатков или остатков конкретной точки;
- управление торговыми точками;
- обработка заявок на индивидуальные букеты.

## Клиентский сайт НЕ БУКЕТ

Клиентская витрина находится в `web/` и сделана на Next.js + Tailwind CSS.

```bash
docker compose up --build
```

Адрес:

```text
http://localhost:3001/
```

Страницы:

- главная;
- каталог с расширенной фильтрацией;
- доставка;
- о нас.

В шапке и футере стоит заглушка логотипа `ЛОГО`, ее можно заменить на свой файл. Для шрифтов подготовлены `@font-face` под локальные `Gotham Pro Medium` и `Gardens CM`.

Клиентский сайт берет данные из API:

```text
GET /api/user/catalog/products/
GET /api/user/catalog/categories/
GET /api/user/site-content/
```

OpenAPI schema:

```text
http://localhost:8000/api/schema/
```

## Авторизация

Регистрация:

```http
POST /api/auth/register/
```

```json
{
  "phone": "+79990000000",
  "first_name": "Иван",
  "last_name": "Иванов",
  "password": "strong-password"
}
```

Получить JWT:

```http
POST /api/auth/token/
```

```json
{
  "phone": "+79990000000",
  "password": "strong-password"
}
```

Использование токена:

```http
Authorization: Bearer <access_token>
```

Обновить access token:

```http
POST /api/auth/token/refresh/
```

## Пользовательские API

Публичный каталог:

```text
GET /api/user/catalog/categories/
GET /api/user/catalog/products/
GET /api/user/catalog/products/{slug}/
GET /api/user/stores/
```

Фильтры товаров:

```text
GET /api/user/catalog/products/?product_type=flower
GET /api/user/catalog/products/?product_type=bouquet
GET /api/user/catalog/products/?product_type=other
GET /api/user/catalog/products/?category__slug=roses
GET /api/user/catalog/products/?search=роза
```

Заявки на индивидуальный букет доступны авторизованным пользователям:

```text
GET /api/user/bouquet-requests/
POST /api/user/bouquet-requests/
```

Для фото используйте `multipart/form-data` с полем `photo`.

Трекинг визита на сайт:

```http
POST /api/user/analytics/track/
```

```json
{
  "event_type": "site_visit"
}
```

Просмотры товаров фиксируются автоматически при запросе:

```text
GET /api/user/catalog/products/{slug}/
```

## Админские API

Все маршруты ниже требуют `Authorization: Bearer <access_token>` пользователя с `is_staff=True`.

Каталог:

```text
/api/admin/catalog/categories/
/api/admin/catalog/products/
/api/admin/catalog/products/{slug}/stock/
```

Остатки по точкам:

```text
/api/admin/catalog/inventory/
```

Точки продаж:

```text
/api/admin/stores/
```

Заявки на букеты:

```text
/api/admin/bouquet-requests/
```

Аналитика:

```text
GET /api/admin/analytics/
GET /api/admin/analytics/?days=7
```

Ответ содержит:

- количество визитов на сайт;
- количество просмотров товаров;
- примерное число уникальных посетителей по IP;
- самые просматриваемые товары;
- остатки товаров по каждой точке.

## Основные сущности

- `Product` - товар: цветок поштучно, букет или другой товар.
- `Category` - категория каталога.
- `StoreLocation` - точка продаж. При миграции создаются `Точка 1` и `Точка 2`.
- `InventoryItem` - остаток конкретного товара на конкретной точке.
- `BouquetRequest` - заявка клиента на индивидуальный букет с возможностью прикрепить фото.
- `AnalyticsEvent` - событие аналитики: визит на сайт или просмотр товара.
