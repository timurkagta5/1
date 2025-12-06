# 🚀 Шпаргалка разработчика CiLibrary

## Быстрые команды

### Локальная разработка
```bash
# Установка
cd backend
pip install -r requirements.txt

# Запуск сервера
python app.py

# Тестирование
python test_api.py

# Проверка настройки
python check_setup.py

# Тестовые данные
python seed_data.py

# Генерация секретного ключа
python generate_secret.py
```

### PythonAnywhere
```bash
# Клонирование
git clone https://github.com/USER/cilibrary.git
cd cilibrary/backend

# Установка зависимостей
pip3 install --user -r requirements.txt

# Инициализация БД
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()

# Обновление кода
cd ~/cilibrary
git pull
# Reload в Web панели
```

---

## API Endpoints (краткая версия)

### Auth
```bash
# Регистрация
POST /api/auth/register
{"username": "user", "email": "email@test.com", "password": "pass"}

# Вход
POST /api/auth/login
{"username": "user", "password": "pass"}
```

### Games
```bash
# Список игр
GET /api/games/recommendations
Headers: Authorization: Bearer TOKEN

# Публикация
POST /api/games/publish
Headers: Authorization: Bearer TOKEN
{"title": "Game", "executable_name": "game.exe", 
 "github_repo": "https://...", "cover_image_url": "https://..."}
```

### Library
```bash
# Моя библиотека
GET /api/library
Headers: Authorization: Bearer TOKEN

# Добавить игру
POST /api/library/add/1
Headers: Authorization: Bearer TOKEN

# Обновить статус
PUT /api/library/update/1
Headers: Authorization: Bearer TOKEN
{"is_installed": true, "install_path": "C:/Games/Game"}
```

### Admin (только Kayzee)
```bash
# Игры на модерации
GET /api/admin/pending
Headers: Authorization: Bearer TOKEN

# Одобрить/отклонить
POST /api/admin/approve/1
Headers: Authorization: Bearer TOKEN
{"action": "approve", "comment": "Good!"}
```

---

## Python примеры

### Регистрация и вход
```python
import requests

BASE = "http://localhost:5000"

# Регистрация
r = requests.post(f"{BASE}/api/auth/register", json={
    "username": "test", "email": "test@test.com", "password": "test123"
})
token = r.json()["token"]

# Использование токена
headers = {"Authorization": f"Bearer {token}"}
games = requests.get(f"{BASE}/api/games/recommendations", headers=headers).json()
```

### Публикация игры
```python
headers = {"Authorization": f"Bearer {token}"}
r = requests.post(f"{BASE}/api/games/publish", headers=headers, json={
    "title": "My Game",
    "executable_name": "game.exe",
    "github_repo": "https://github.com/user/game",
    "cover_image_url": "https://picsum.photos/300/400"
})
```

---

## Работа с БД

### Консоль Python
```python
from app import app, db
from models import User, Game, UserLibrary

with app.app_context():
    # Статистика
    print(f"Users: {User.query.count()}")
    print(f"Games: {Game.query.count()}")
    
    # Найти пользователя
    user = User.query.filter_by(username='Kayzee').first()
    
    # Изменить пароль
    user.set_password('newpass')
    db.session.commit()
    
    # Сделать админом
    user.is_admin = True
    db.session.commit()
    
    # Удалить игру
    game = Game.query.get(1)
    db.session.delete(game)
    db.session.commit()
```

### Сброс БД
```bash
rm cilibrary.db
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

---

## Тестовые данные

### Админ (создается автоматически)
- Username: `Kayzee`
- Password: `admin123`

### Тестовые игры
```bash
python seed_data.py
```

Добавляет 5 игр:
1. Space Adventure
2. Pixel Platformer
3. Racing Simulator
4. RPG Quest
5. Puzzle Master (pending)

---

## Troubleshooting

### 502 Bad Gateway
1. Проверь Error log
2. Проверь путь в WSGI
3. `pip3 install --user -r requirements.txt`

### ImportError
```bash
pip3 install --user -r requirements.txt
```

### Токен не работает
1. Получи новый токен через login
2. Проверь формат: `Authorization: Bearer TOKEN`
3. Не меняй JWT_SECRET_KEY

### БД не создается
```python
from app import app, db
with app.app_context():
    db.create_all()
```

---

## Полезные ссылки

- **QUICKSTART.md** - Быстрый старт
- **DEPLOY.md** - Деплой на PythonAnywhere
- **API_EXAMPLES.md** - Все примеры запросов
- **FAQ.md** - Частые вопросы
- **DEPLOYMENT_CHECKLIST.md** - Чеклист деплоя

---

## Коды ответов

- `200` - OK
- `201` - Created
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `500` - Server Error

---

## Переменные окружения

```bash
# .env файл
JWT_SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///cilibrary.db
FLASK_ENV=development
FLASK_DEBUG=True
```

---

## Git команды

```bash
# Первый коммит
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/USER/cilibrary.git
git push -u origin main

# Обновление
git add .
git commit -m "Update"
git push

# На PythonAnywhere
cd ~/cilibrary
git pull
```

---

## Frontend интеграция

### C++ код
```cpp
// Изменить URL API
const std::string API_URL = "https://USERNAME.pythonanywhere.com";

// Хранение токена
std::string auth_token;

// Запрос с токеном
headers["Authorization"] = "Bearer " + auth_token;
```

---

## Безопасность

✅ **Делай:**
- Используй длинный JWT_SECRET_KEY
- Не коммить .env в Git
- Используй HTTPS на production
- Хешируй пароли (уже реализовано)

❌ **Не делай:**
- Не храни пароли в открытом виде
- Не коммить токены
- Не используй один ключ для dev и prod

---

## Производительность

- Добавь индексы в БД
- Используй пагинацию
- Кэшируй частые запросы
- Оптимизируй N+1 запросы

---

**Нужна помощь?** Читай FAQ.md или проверь Error log!
