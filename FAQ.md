# ❓ Часто задаваемые вопросы (FAQ)

## Общие вопросы

### Почему PythonAnywhere?
- ✅ Бесплатный тариф навсегда
- ✅ HTTPS из коробки
- ✅ Простой деплой
- ✅ Не нужна кредитная карта
- ✅ Подходит для учебных проектов

### Какие ограничения бесплатного тарифа?
- 512 MB места для БД
- Нельзя загружать файлы (используем URL)
- Ограниченный список внешних API
- Приложение "засыпает" через 3 месяца без активности
- Один Web app

### Можно ли использовать другой хостинг?
Да! Код работает на любом хостинге с Python:
- Heroku (бесплатный тариф убрали)
- Railway.app
- Render.com
- Vercel (с адаптацией)
- Свой VPS

---

## Деплой и настройка

### Как изменить пароль админа Kayzee?
```python
# В консоли Python на PythonAnywhere
from app import app, db
from models import User

with app.app_context():
    admin = User.query.filter_by(username='Kayzee').first()
    admin.set_password('новый_пароль')
    db.session.commit()
    print("Пароль изменен!")
```

### Как добавить еще одного админа?
```python
from app import app, db
from models import User

with app.app_context():
    user = User.query.filter_by(username='username').first()
    user.is_admin = True
    db.session.commit()
```

### Как сбросить базу данных?
```bash
cd ~/cilibrary/backend
rm cilibrary.db
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Где хранятся изображения?
На бесплатном тарифе используются URL изображений:
- GitHub (raw.githubusercontent.com)
- Imgur
- Picsum (для тестов)
- Любой публичный CDN

### Как обновить код после изменений?
```bash
cd ~/cilibrary
git pull
# Затем Reload в Web панели
```

---

## Ошибки и решения

### 502 Bad Gateway
**Причины:**
- Неправильный путь в WSGI файле
- Не установлены зависимости
- Синтаксическая ошибка в коде

**Решение:**
1. Проверь Error log в разделе Web
2. Проверь путь в WSGI: `/home/USERNAME/cilibrary/backend`
3. Переустанови зависимости: `pip3 install --user -r requirements.txt`

### ImportError: No module named 'flask'
**Решение:**
```bash
pip3 install --user -r requirements.txt
```

### Database is locked
**Причина:** SQLite не поддерживает много одновременных записей

**Решение:**
- Это нормально для SQLite
- Для production используй PostgreSQL (платный тариф)
- Или уменьши количество одновременных запросов

### CORS ошибка в браузере
**Решение:**
В `app.py` уже настроен CORS для всех доменов.
Если нужно ограничить:
```python
CORS(app, origins=["https://your-domain.com"])
```

### Токен не работает (401 Unauthorized)
**Причины:**
- Токен истек (30 дней)
- Неправильный формат заголовка
- Изменился JWT_SECRET_KEY

**Решение:**
1. Получи новый токен через `/api/auth/login`
2. Проверь заголовок: `Authorization: Bearer TOKEN`
3. Не меняй JWT_SECRET_KEY после создания токенов

### Игра не отображается после публикации
**Причина:** Игра ждет модерации

**Решение:**
1. Войди как админ Kayzee
2. Открой `/api/admin/pending`
3. Одобри игру через `/api/admin/approve/<game_id>`

---

## Разработка

### Как добавить новое поле в модель?
1. Измени модель в `models.py`
2. Удали старую БД: `rm cilibrary.db`
3. Создай новую: `python3` → `db.create_all()`

Для production используй Flask-Migrate (миграции).

### Как добавить новый endpoint?
```python
@app.route('/api/new-endpoint', methods=['GET'])
@jwt_required()  # Если нужна авторизация
def new_endpoint():
    user_id = get_jwt_identity()
    # Твоя логика
    return jsonify({'message': 'Success'}), 200
```

### Как протестировать API локально?
```bash
# Запусти сервер
python app.py

# В другом терминале
python test_api.py
```

### Как добавить валидацию данных?
Используй Flask-Marshmallow или Pydantic:
```python
from marshmallow import Schema, fields, validate

class GameSchema(Schema):
    title = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    executable_name = fields.Str(required=True)
```

---

## Frontend интеграция

### Как подключить C++ клиент к API?
В коде измени URL:
```cpp
const std::string API_URL = "https://USERNAME.pythonanywhere.com";
```

### Как хранить токен в C++ приложении?
```cpp
// В памяти (простой вариант)
std::string auth_token;

// В файле (безопаснее)
std::ofstream file("token.dat");
file << token;
file.close();
```

### Как обрабатывать ошибки API?
```cpp
if (response.status_code == 401) {
    // Токен истек, нужен повторный вход
    ShowLoginScreen();
} else if (response.status_code >= 500) {
    // Ошибка сервера
    ShowErrorMessage("Сервер недоступен");
}
```

---

## Безопасность

### Безопасен ли JWT_SECRET_KEY в WSGI файле?
Да, WSGI файл не доступен публично. Но лучше:
1. Использовать переменные окружения
2. Не коммитить в Git
3. Использовать длинный случайный ключ

### Как защититься от брутфорса?
Добавь Flask-Limiter:
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/auth/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    # ...
```

### Нужно ли хешировать пароли?
Да! В проекте уже используется `werkzeug.security`:
```python
user.set_password('password')  # Хеширует
user.check_password('password')  # Проверяет
```

---

## Производительность

### Как ускорить API?
1. Добавь индексы в БД
2. Используй кэширование (Flask-Caching)
3. Оптимизируй запросы (избегай N+1)
4. Используй пагинацию для списков

### Сколько пользователей выдержит бесплатный тариф?
- Для учебного проекта: достаточно
- Для production: 100-1000 пользователей в день
- Для высоких нагрузок: нужен платный тариф или VPS

---

## Дополнительные возможности

### Как добавить email уведомления?
На бесплатном тарифе нельзя отправлять email.
Альтернативы:
- Telegram бот (через API)
- Push уведомления в frontend
- Webhook на внешний сервис

### Как добавить поиск игр?
```python
@app.route('/api/games/search', methods=['GET'])
@jwt_required()
def search_games():
    query = request.args.get('q', '')
    games = Game.query.filter(
        Game.title.ilike(f'%{query}%'),
        Game.status == 'approved'
    ).all()
    return jsonify([...]), 200
```

### Как добавить рейтинги?
Создай новую модель:
```python
class Rating(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    game_id = db.Column(db.Integer, db.ForeignKey('game.id'))
    rating = db.Column(db.Integer)  # 1-5
    comment = db.Column(db.Text)
```

---

## Полезные ссылки

- [PythonAnywhere Help](https://help.pythonanywhere.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [JWT.io](https://jwt.io/) - Декодер токенов

---

**Не нашел ответ?** Проверь:
1. Error log на PythonAnywhere
2. `DEPLOY.md` - подробная инструкция
3. `API_EXAMPLES.md` - примеры запросов
4. GitHub Issues проекта
