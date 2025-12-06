# Деплой на PythonAnywhere (бесплатный тариф)

## Шаг 1: Регистрация
1. Зарегистрируйся на https://www.pythonanywhere.com
2. Выбери бесплатный тариф (Free tier)

## Шаг 2: Загрузка кода
1. Открой консоль Bash на PythonAnywhere
2. Клонируй репозиторий:
```bash
git clone https://github.com/YOUR_USERNAME/cilibrary.git
cd cilibrary/backend
```

## Шаг 3: Установка зависимостей
```bash
pip3 install --user -r requirements.txt
```

## Шаг 4: Настройка Web App
1. Перейди в раздел "Web" на PythonAnywhere
2. Нажми "Add a new web app"
3. Выбери "Manual configuration" и Python 3.10
4. В разделе "Code":
   - Source code: `/home/YOUR_USERNAME/cilibrary/backend`
   - WSGI configuration file: отредактируй файл и замени содержимое на:

```python
import sys
import os

# Замени YOUR_USERNAME на свой username
path = '/home/YOUR_USERNAME/cilibrary/backend'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

## Шаг 5: Настройка переменных окружения
В WSGI файле добавь перед импортом app:
```python
os.environ['JWT_SECRET_KEY'] = 'твой-секретный-ключ-здесь'
```

## Шаг 6: Инициализация БД
В консоли Bash:
```bash
cd ~/cilibrary/backend
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

## Шаг 7: Перезапуск
1. Вернись в раздел "Web"
2. Нажми зеленую кнопку "Reload"
3. Твой API доступен по адресу: `https://YOUR_USERNAME.pythonanywhere.com`

## Важные ограничения бесплатного тарифа:
- ❌ Нельзя загружать файлы (используем URL изображений)
- ❌ Ограниченный список внешних сайтов для запросов
- ✅ SQLite база данных работает
- ✅ HTTPS включен по умолчанию
- ⏰ Приложение "засыпает" через 3 месяца без активности

## Тестирование API
```bash
# Регистрация
curl -X POST https://YOUR_USERNAME.pythonanywhere.com/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"test123"}'

# Вход
curl -X POST https://YOUR_USERNAME.pythonanywhere.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"Kayzee","password":"admin123"}'
```

## Обновление кода
```bash
cd ~/cilibrary
git pull
# Перезагрузи Web app в панели управления
```

## Добавление тестовых данных
```bash
cd ~/cilibrary/backend
python3 seed_data.py
```

## Полезные команды

### Просмотр логов
В разделе "Web" на PythonAnywhere есть ссылки на:
- Error log - ошибки приложения
- Server log - логи сервера
- Access log - логи запросов

### Проверка БД
```bash
cd ~/cilibrary/backend
python3
>>> from app import app, db
>>> from models import User, Game
>>> with app.app_context():
...     print(f"Пользователей: {User.query.count()}")
...     print(f"Игр: {Game.query.count()}")
>>> exit()
```

### Сброс БД (осторожно!)
```bash
cd ~/cilibrary/backend
rm cilibrary.db
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

## Настройка CORS для frontend
В файле `app.py` уже настроен CORS для всех доменов.
Если нужно ограничить, измени:
```python
CORS(app, origins=["https://your-frontend-domain.com"])
```

## Советы по оптимизации

1. **Кэширование**: На бесплатном тарифе нет Redis, но можно использовать Flask-Caching с simple backend
2. **Изображения**: Используй бесплатные CDN (imgur, cloudinary, GitHub raw)
3. **База данных**: SQLite ограничена 512MB на бесплатном тарифе
4. **Время выполнения**: Запросы не должны выполняться дольше 5 минут

## Troubleshooting

### Ошибка "No module named 'flask'"
```bash
pip3 install --user -r requirements.txt
```

### Ошибка 502 Bad Gateway
- Проверь WSGI файл (правильный путь?)
- Проверь Error log в разделе Web
- Убедись, что все зависимости установлены

### База данных не создается
```bash
cd ~/cilibrary/backend
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
...     print("БД создана!")
>>> exit()
```
