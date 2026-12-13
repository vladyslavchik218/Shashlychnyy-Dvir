# Шашличний Двір

Вітрина ресторану шашлику (м. Чернівці, вул. Південно-Кільцева, 45А).
Каталог товарів, кошик та оформлення замовлення через Telegram / WhatsApp.

## Стек

- Flask + Jinja2 — локальний запуск і рендеринг шаблонів
- Vanilla JS (`static/js/main.js`) — каталог, кошик (localStorage), checkout
- Netlify — хостинг статичного сайту

## Локальний запуск

```bash
pip install -r requirements.txt
python main.py
```

Сайт буде доступний на http://localhost:5000

## Деплой на Netlify

`netlify.toml` запускає `export_static.py`, який рендерить шаблони у `dist/`
і копіює `static/`. Жодного серверного бекенду на проді немає — усі замовлення
надсилаються клієнтом у месенджер ресторану.

## Структура

- `main.py` — Flask-роути (`/`, `/basket`, `/about`, `/login`)
- `templates/` — Jinja-шаблони (`base.html` — шапка/кошик/modal, `index.html` — каталог)
- `static/js/main.js` — дані товарів (`products`, `sauces`), логіка кошика та checkout
- `static/css/style.css` — стилі
- `export_static.py` — генерація статичного `dist/` для Netlify
