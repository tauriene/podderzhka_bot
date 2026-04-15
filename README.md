# pooderzhkaa_bot

Telegram-бот для сбора заявок пользователей и автоматической записи данных в Google Sheets.

[@pooderzhkaa_bot](https://t.me/pooderzhkaa_bot)

## Команды

- /start - главное меню
- /form - оставить заявку
- /list - список заявок

# Библиотеки

- aiogram
- aiogram-dialog
- gspread-asyncio
- google-auth
- pydantic-settings

## Установка

1. Клонируйте репозиторий:
    ```bash
    git clone https://github.com/tauriene/podderzhka_bot.git
    cd podderzhka_bot
    ```
2. Создайте таблицу в Google Sheets.

3. Создайте Service Account и скачайте `credentials.json`.
   Подробнее [тут](https://docs.gspread.org/en/v6.1.4/oauth2.html#for-bots-using-service-account). Поместите файл в
   корень проекта.

4. Переименуйте `admins.example.json` в `admins.json` и добавьте Telegram ID админов.

5. Переименуйте `.env.example` в `.env` и заполните необходимые значения.

6. Запустите бота:
    ```bash
   docker compose up --build
    ```

