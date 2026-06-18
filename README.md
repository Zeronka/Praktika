# 📦 Проект: Быстрая загрузка товаров с Redis и ролями

## 📌 Описание

Данный проект реализует API для получения списка товаров с разделением по ролям пользователей.

Используется:
- PostgreSQL — хранение данных
- Redis — кэширование для ускорения запросов
- FastAPI — REST API
- Docker — запуск проекта одной командой

---

## ⚙️ Функционал

- 3 роли пользователей:
  - user
  - manager
  - admin

- У каждой роли есть 100 товаров
- Пользователь получает только товары своей роли
- Используется кэширование через Redis для ускорения загрузки

---

## 🚀 Запуск проекта

### 1. Клонировать проект

```bash
git clone <repo-url>
cd project
```

---

### 2. Запуск через Docker

```bash
docker compose up --build
```

После запуска сервис будет доступен:

```
http://localhost:8000
```

---

## 📡 API

### Получить товары

```http
GET /products?role=user
GET /products?role=manager
GET /products?role=admin
```

---

## ⚡ Как работает кэш

1. Запрос приходит в API
2. Сначала проверяется Redis
3. Если данных нет — запрос идёт в PostgreSQL
4. Результат сохраняется в Redis
5. Следующие запросы берутся из Redis (быстрее)

---

## 🗄️ База данных

Используется PostgreSQL.

Таблица:

```
products
- id
- name
- role
```

---

## 🐳 Docker

Сервис состоит из:

- backend (FastAPI)
- postgres
- redis

---

## 📊 Пример данных

```
user_product_1
user_product_2
...
manager_product_1
admin_product_1
```

---

## 🧑‍💻 Коммиты (рекомендуется)

Для хорошего вида в Git:

- init project
- add fastapi structure
- add postgres connection
- add redis cache
- add product model
- add seed data
- add api endpoint
- add docker setup
- add readme
```

---

## 📌 Примечание

Проект демонстрирует:
- работу с API
- работу с БД
- кэширование
- разделение доступа по ролям
- контейнеризацию
