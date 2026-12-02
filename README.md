# Чат-бот на Python: консоль, Telegram и веб-интерфейс

Один бот — три интерфейса над общей логикой в `bot.py`:

- **Консоль** — `python bot.py`
- **Telegram** — `BOT_TOKEN=ваш_токен python telegram_bot.py`
- **Веб на Flask** — `python app.py`, откройте `http://127.0.0.1:5000`

Бот понимает приветствия, считает примеры (`посчитай 2+2*10`),
показывает время и рассказывает шутки. Свои ответы легко добавлять
в словарь `FAQ` — они заработают сразу во всех трёх интерфейсах.

## Быстрый старт

```bash
git clone https://github.com/ВАШ_ЛОГИН/flask-chatbot.git
cd flask-chatbot
pip install -r requirements.txt
python app.py
```

Для консольной версии зависимости не нужны, для Telegram — только `python-telegram-bot`.

## Telegram: как получить токен

1. Откройте в Telegram бота [@BotFather](https://t.me/BotFather).
2. Отправьте `/newbot`, придумайте имя и username (оканчивается на `bot`).
3. BotFather пришлёт токен вида `1234567890:AA...` — сохраните его.
   **Никогда не выкладывайте токен в открытый репозиторий!**

## Веб-версия: запуск для публичного доступа

Встроенный сервер Flask годится только для разработки. Для «боевого» запуска:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Тесты

```bash
python -m unittest test_bot.py -v
python -m unittest test_app.py -v
```

## Как добавить свои ответы

В файле `bot.py` найдите словарь `FAQ` и добавьте строку:

```python
r"погода": ["За окном консоли всегда ясно :)"],
```

Регулярное выражение проверяется по подстроке, поэтому `погода` сработает
и для «Какая погода?», и для «Погода супер».

## Структура проекта

```
flask-chatbot/
├── bot.py              # логика ответов (общая для всех интерфейсов)
├── telegram_bot.py     # Telegram-обёртка
├── app.py              # веб-сервер на Flask
├── templates/
│   └── index.html      # страница чата
├── static/
│   └── style.css       # оформление
├── test_bot.py         # тесты логики
├── test_app.py         # тесты веб-версии
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

Лицензия: MIT.
