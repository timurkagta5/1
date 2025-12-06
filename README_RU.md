# 🎮 CiLibrary Backend - Инструкция на русском

## 🚀 Что это?

Backend для библиотеки игр CiLibrary. Написан на Python Flask, работает на бесплатном хостинге PythonAnywhere.

## ⚡ Быстрый старт (5 минут)

### Локально
```bash
pip install -r requirements.txt
python app.py
```

Готово! API работает на `http://localhost:5000`

### На PythonAnywhere (бесплатно)
1. Зарегистрируйся на https://www.pythonanywhere.com
2. Следуй инструкции в **QUICKSTART.md**
3. Готово! API работает на `https://твой-username.pythonanywhere.com`

## 📚 Документация

### Для начинающих
- **QUICKSTART.md** ⭐ - Начни отсюда! Быстрый старт за 5-10 минут
- **CHEATSHEET.md** - Шпаргалка с командами и примерами

### Для деплоя
- **DEPLOYMENT_CHECKLIST.md** - Пошаговый чеклист (ничего не забудешь)
- **DEPLOY.md** - Подробная инструкция по деплою

### Для разработки
- **API_EXAMPLES.md** - Примеры всех API запросов
- **FAQ.md** - Ответы на частые вопросы

### Утилиты
- **test_api.py** - Автоматическое тестирование
- **seed_data.py** - Добавление тестовых игр
- **check_setup.py** - Проверка настройки
- **generate_secret.py** - Генератор секретного ключа

## 🎯 Что умеет API?

### Авторизация
- ✅ Регистрация пользователей
- ✅ Вход в систему
- ✅ JWT токены (действуют 30 дней)

### Игры
- ✅ Список одобренных игр
- ✅ Публикация новых игр
- ✅ Модерация админом

### Библиотека
- ✅ Добавление игр в библиотеку
- ✅ Отслеживание установленных игр
- ✅ Хранение путей установки

### Админ-панель
- ✅ Просмотр игр на модерации
- ✅ Одобрение/отклонение игр
- ✅ Комментарии к решениям

## 🔑 Тестовые данные

**Админ (создается автоматически):**
- Username: `Kayzee`
- Password: `admin123`

**Добавить тестовые игры:**
```bash
python seed_data.py
```

## 🧪 Тестирование

```bash
# Проверка настройки
python check_setup.py

# Автоматические тесты
python test_api.py
```

## 📡 Примеры использования

### Регистрация
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"test123"}'
```

### Вход
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"Kayzee","password":"admin123"}'
```

### Получить игры
```bash
curl -X GET http://localhost:5000/api/games/recommendations \
  -H "Authorization: Bearer ВАШ_ТОКЕН"
```

**Больше примеров:** API_EXAMPLES.md

## 💡 Особенности для PythonAnywhere

### ✅ Работает на бесплатном тарифе:
- SQLite база данных (до 512MB)
- HTTPS из коробки
- JWT авторизация
- CORS для frontend

### ⚠️ Ограничения:
- Нельзя загружать файлы → используем URL изображений
- Ограниченный список внешних API
- Приложение "засыпает" через 3 месяца без активности

## 🛠️ Технологии

- **Flask** - веб-фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **Flask-JWT-Extended** - JWT авторизация
- **Flask-CORS** - поддержка CORS
- **SQLite** - база данных

## 📂 Структура файлов

```
backend/
├── app.py              # Главное приложение
├── models.py           # Модели БД
├── wsgi.py            # Для PythonAnywhere
├── requirements.txt   # Зависимости
│
├── 📚 Документация
├── QUICKSTART.md
├── DEPLOY.md
├── API_EXAMPLES.md
├── FAQ.md
└── CHEATSHEET.md
```

## 🔧 Разработка

### Добавить новый endpoint
```python
@app.route('/api/new-endpoint', methods=['GET'])
@jwt_required()
def new_endpoint():
    user_id = get_jwt_identity()
    return jsonify({'message': 'Success'}), 200
```

### Работа с БД
```python
from app import app, db
from models import User, Game

with app.app_context():
    # Получить всех пользователей
    users = User.query.all()
    
    # Найти игру
    game = Game.query.filter_by(title='Space Adventure').first()
    
    # Создать пользователя
    user = User(username='test', email='test@test.com')
    user.set_password('password')
    db.session.add(user)
    db.session.commit()
```

## 🐛 Решение проблем

### Ошибка 502 Bad Gateway
1. Проверь Error log на PythonAnywhere
2. Проверь путь в WSGI файле
3. Переустанови зависимости

### Токен не работает
1. Получи новый токен через `/api/auth/login`
2. Проверь формат: `Authorization: Bearer TOKEN`
3. Не меняй JWT_SECRET_KEY после создания токенов

### База данных не создается
```python
from app import app, db
with app.app_context():
    db.create_all()
```

**Больше решений:** FAQ.md

## 📖 Порядок изучения

1. **README_RU.md** (этот файл) - Обзор
2. **QUICKSTART.md** - Быстрый старт
3. **API_EXAMPLES.md** - Примеры использования
4. **DEPLOY.md** - Деплой на PythonAnywhere
5. **FAQ.md** - При возникновении вопросов

## 🎓 Полезные команды

```bash
# Локальная разработка
python app.py                    # Запуск сервера
python test_api.py              # Тестирование
python seed_data.py             # Тестовые данные
python check_setup.py           # Проверка настройки
python generate_secret.py      # Генерация ключа

# PythonAnywhere
cd ~/cilibrary && git pull      # Обновление кода
pip3 install --user -r requirements.txt  # Установка зависимостей
# Reload в Web панели           # Перезапуск
```

## 🌐 Ссылки

- [PythonAnywhere](https://www.pythonanywhere.com) - Бесплатный хостинг
- [Flask Docs](https://flask.palletsprojects.com/) - Документация Flask
- [SQLAlchemy](https://docs.sqlalchemy.org/) - Документация ORM

## 📝 TODO

- [ ] Добавить поиск игр
- [ ] Система рейтингов
- [ ] Категории и теги
- [ ] Email уведомления (через Telegram bot)
- [ ] Пагинация списков

## 💬 Поддержка

Если что-то не работает:
1. Проверь **FAQ.md**
2. Проверь Error log на PythonAnywhere
3. Запусти `python check_setup.py`
4. Прочитай **DEPLOY.md**

## 📄 Лицензия

MIT License - используй свободно!

---

**Готов начать?** Открывай **QUICKSTART.md** и вперед! 🚀
