# 📡 Примеры API запросов

## Базовый URL

**Локально:** `http://localhost:5000`  
**PythonAnywhere:** `https://YOUR_USERNAME.pythonanywhere.com`

---

## 🔐 Авторизация

### Регистрация нового пользователя

```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "newuser",
    "email": "user@example.com",
    "password": "securepass123"
  }'
```

**Ответ:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "username": "newuser",
  "is_admin": false
}
```

### Вход в систему

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "Kayzee",
    "password": "admin123"
  }'
```

**Ответ:**
```json
{
  "token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "username": "Kayzee",
  "is_admin": true
}
```

---

## 🎮 Игры

### Получить рекомендации (список игр)

```bash
curl -X GET http://localhost:5000/api/games/recommendations \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Ответ:**
```json
[
  {
    "id": 1,
    "title": "Space Adventure",
    "cover_image": "https://picsum.photos/seed/game1/300/400",
    "publisher": "Kayzee"
  },
  {
    "id": 2,
    "title": "Pixel Platformer",
    "cover_image": "https://picsum.photos/seed/game2/300/400",
    "publisher": "Kayzee"
  }
]
```

### Опубликовать игру

```bash
curl -X POST http://localhost:5000/api/games/publish \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My Awesome Game",
    "executable_name": "game.exe",
    "github_repo": "https://github.com/myuser/awesome-game",
    "cover_image_url": "https://picsum.photos/seed/mygame/300/400"
  }'
```

**Ответ:**
```json
{
  "message": "Игра отправлена на модерацию",
  "game_id": 6
}
```

---

## 📚 Библиотека

### Получить мою библиотеку

```bash
curl -X GET http://localhost:5000/api/library \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Ответ:**
```json
[
  {
    "id": 1,
    "title": "Space Adventure",
    "cover_image": "https://picsum.photos/seed/game1/300/400",
    "executable_name": "space_adventure.exe",
    "github_repo": "https://github.com/example/space-adventure",
    "is_installed": true,
    "install_path": "C:/Games/SpaceAdventure"
  }
]
```

### Добавить игру в библиотеку

```bash
curl -X POST http://localhost:5000/api/library/add/1 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Ответ:**
```json
{
  "message": "Игра добавлена в библиотеку"
}
```

### Обновить статус установки

```bash
curl -X PUT http://localhost:5000/api/library/update/1 \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "is_installed": true,
    "install_path": "C:/Games/SpaceAdventure"
  }'
```

**Ответ:**
```json
{
  "message": "Обновлено"
}
```

---

## 👑 Админ (только для Kayzee)

### Получить игры на модерации

```bash
curl -X GET http://localhost:5000/api/admin/pending \
  -H "Authorization: Bearer ADMIN_TOKEN_HERE"
```

**Ответ:**
```json
[
  {
    "id": 1,
    "game_id": 5,
    "title": "Puzzle Master",
    "publisher": "someuser",
    "created_at": "2024-01-15T10:30:00"
  }
]
```

### Одобрить игру

```bash
curl -X POST http://localhost:5000/api/admin/approve/5 \
  -H "Authorization: Bearer ADMIN_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "approve",
    "comment": "Отличная игра!"
  }'
```

**Ответ:**
```json
{
  "message": "Решение принято"
}
```

### Отклонить игру

```bash
curl -X POST http://localhost:5000/api/admin/approve/5 \
  -H "Authorization: Bearer ADMIN_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "reject",
    "comment": "Не соответствует требованиям"
  }'
```

---

## 🐍 Python примеры

### Полный workflow

```python
import requests

BASE_URL = "http://localhost:5000"

# 1. Регистрация
response = requests.post(f"{BASE_URL}/api/auth/register", json={
    "username": "testuser",
    "email": "test@test.com",
    "password": "test123"
})
token = response.json()["token"]

# 2. Получить рекомендации
headers = {"Authorization": f"Bearer {token}"}
games = requests.get(f"{BASE_URL}/api/games/recommendations", headers=headers).json()
print(f"Найдено игр: {len(games)}")

# 3. Добавить первую игру в библиотеку
if games:
    game_id = games[0]["id"]
    requests.post(f"{BASE_URL}/api/library/add/{game_id}", headers=headers)
    print(f"Добавлена игра: {games[0]['title']}")

# 4. Проверить библиотеку
library = requests.get(f"{BASE_URL}/api/library", headers=headers).json()
print(f"В библиотеке: {len(library)} игр")
```

---

## 🔧 Тестирование с Postman

1. Импортируй коллекцию (создай новую)
2. Создай переменную окружения `base_url` = `http://localhost:5000`
3. Создай переменную `token` для хранения JWT токена
4. После логина сохрани токен: `pm.environment.set("token", pm.response.json().token)`
5. Используй `{{token}}` в заголовках Authorization

---

## ⚠️ Коды ошибок

- `200` - Успешно
- `201` - Создано
- `400` - Неверный запрос (проверь данные)
- `401` - Не авторизован (неверный токен или пароль)
- `403` - Доступ запрещен (не админ)
- `404` - Не найдено
- `500` - Ошибка сервера (проверь логи)

---

## 💡 Советы

1. **Сохраняй токен** после логина для последующих запросов
2. **Токен действителен 30 дней** (настраивается в app.py)
3. **Используй HTTPS** на production (PythonAnywhere)
4. **URL изображений** должны быть доступны публично
5. **GitHub репозитории** должны быть публичными для скачивания
