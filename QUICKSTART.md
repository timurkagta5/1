# 🚀 Быстрый старт CiLibrary Backend

## Локальная разработка (5 минут)

```bash
# 1. Установи зависимости
cd backend
pip install -r requirements.txt

# 2. Запусти сервер
python app.py

# 3. Тестируй API (в другом терминале)
python test_api.py

# 4. Добавь тестовые игры (опционально)
python seed_data.py
```

API доступен на: `http://localhost:5000`

## Деплой на PythonAnywhere (10 минут)

```bash
# 1. На PythonAnywhere в консоли Bash
git clone https://github.com/YOUR_USERNAME/cilibrary.git
cd cilibrary/backend
pip3 install --user -r requirements.txt

# 2. Создай Web app (Manual configuration, Python 3.10)

# 3. Отредактируй WSGI файл (замени YOUR_USERNAME):
import sys
path = '/home/YOUR_USERNAME/cilibrary/backend'
if path not in sys.path:
    sys.path.append(path)
from app import app as application

# 4. Инициализируй БД
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()

# 5. Reload Web app
```

API доступен на: `https://YOUR_USERNAME.pythonanywhere.com`

## Тестовые аккаунты

**Админ:**
- Username: `Kayzee`
- Password: `admin123`

**Создай своего пользователя:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"myuser","email":"my@email.com","password":"mypass"}'
```

## Основные эндпоинты

### Авторизация
- `POST /api/auth/register` - Регистрация
- `POST /api/auth/login` - Вход

### Игры
- `GET /api/games/recommendations` - Список игр
- `POST /api/games/publish` - Опубликовать игру

### Библиотека
- `GET /api/library` - Моя библиотека
- `POST /api/library/add/<game_id>` - Добавить в библиотеку

### Админ (только для Kayzee)
- `GET /api/admin/pending` - Игры на модерации
- `POST /api/admin/approve/<game_id>` - Одобрить/отклонить

## Важно для PythonAnywhere

✅ **Работает:**
- SQLite база данных
- JWT авторизация
- CORS для frontend
- URL изображений

❌ **Не работает на бесплатном тарифе:**
- Загрузка файлов (используй URL)
- Внешние API (ограниченный список)
- WebSockets

## Следующие шаги

1. Сгенерируй секретный ключ: `python generate_secret.py`
2. Следуй чеклисту деплоя: `DEPLOYMENT_CHECKLIST.md`
3. Добавь свои игры через API
4. Настрой frontend для работы с твоим API

## 📚 Полезные файлы

- `DEPLOYMENT_CHECKLIST.md` - Пошаговый чеклист деплоя
- `DEPLOY.md` - Подробная инструкция
- `API_EXAMPLES.md` - Примеры всех запросов
- `test_api.py` - Автоматическое тестирование
- `seed_data.py` - Добавление тестовых игр

---

**Нужна помощь?** Проверь логи в разделе "Web" на PythonAnywhere
