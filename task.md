# Проект Book Shop

**Описание:**  
Сайт, на котором можно ознакомиться с доступными книгами и, при необходимости, скачать их.

---

## Приложения (Apps)

- **accounts** — регистрация и авторизация пользователей  
- **home** — лендинг с информацией о сайте и его назначении (доступен без авторизации)  
- **book** — просмотр списка книг и детальной информации о книге (требуется авторизация)

---

## Шаблоны (templates)

- **base.html** — главный шаблон
- **index.html** — страница для ознакомления (нет авторизации)
- **books.html** — страница списка книг (требуется авторизация)
- **book_detail.html** — подробная страница книги (требуется авторизация)

---

## Модели

### accounts

- **User**  
  - `username`  
  - `first_name`  
  - `last_name`  
  - `email`  
  - `password`  

### home

- **Нет моделей**

### book

- **Author**  
  - `full_name`  
  - `birth_date`  
  - `bio`  
  - `created_at`  
  - `upload_at`  

- **Genre**  
  - `name`  
  - `created_at`  
  - `upload_at`  

- **Tag**  
  - *(поля не указаны)*

- **Book**  
  - `authors`  
  - `title`  
  - `annotation`  
  - `description`  
  - `publication_year`  
  - `age_rating`  
  - `tags`  
  - `genres`  
  - `created_at`  
  - `upload_at`