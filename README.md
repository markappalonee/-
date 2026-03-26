# Фото-маркетплейс (Django + DRF)

Готовый backend-проект для учебного фронтенда.

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Миграции

```bash
python backend/manage.py migrate
```

## Запуск

```bash
python backend/manage.py runserver
```

## API

### Аутентификация
- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/refresh`

### Категории
- `GET /api/categories`
- `GET /api/categories/{slug}`

### Фото
- `GET /api/photos`
- `GET /api/photos/{id}`
- `GET /api/photos/category/{slug}`
- `GET /api/photos/{id}/download`

Сортировка:
- `/api/photos?sort=price`
- `/api/photos?sort=-price`
- `/api/photos?sort=likes`
- `/api/photos?sort=new`

Пагинация включена глобально (10 объектов на страницу).

### Лайки
- `POST /api/photos/{id}/like`
- `DELETE /api/photos/{id}/like`

### Корзина
- `GET /api/cart`
- `POST /api/cart/add` (body: `{ "photo_id": 1 }`)
- `DELETE /api/cart/remove/{id}`

### Заказы
- `POST /api/orders/create` — создать заказ из текущей корзины
- `POST /api/orders/{id}/pay` — тестовая оплата

Поведение оплаты:
- статус заказа меняется на `paid`
- создаются записи `PurchasedPhoto`
- корзина пользователя очищается

### Покупки
- `GET /api/purchases`

## Админка
`/admin`:
- создавать категории
- загружать фото
- задавать цены

## Важно про доступ к фото
- До покупки API возвращает размытую превью-версию.
- После покупки можно скачать оригинал через `/api/photos/{id}/download`.
- Если фото не куплено — вернется `403`.

## Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Сборка production:

```bash
npm run build
npm run preview
```
