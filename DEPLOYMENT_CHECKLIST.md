# ✅ Чеклист деплоя на PythonAnywhere

## Перед деплоем

- [ ] Код протестирован локально (`python test_api.py`)
- [ ] Все зависимости в `requirements.txt`
- [ ] Сгенерирован секретный ключ (`python generate_secret.py`)
- [ ] `.gitignore` настроен (не коммитим `.env`, `*.db`)
- [ ] Код залит на GitHub

## Регистрация на PythonAnywhere

- [ ] Зарегистрирован аккаунт на https://www.pythonanywhere.com
- [ ] Выбран бесплатный тариф (Free tier)
- [ ] Подтвержден email

## Загрузка кода

- [ ] Открыта консоль Bash
- [ ] Клонирован репозиторий: `git clone https://github.com/USER/cilibrary.git`
- [ ] Перешел в директорию: `cd cilibrary/backend`

## Установка зависимостей

- [ ] Выполнено: `pip3 install --user -r requirements.txt`
- [ ] Проверено: `pip3 list | grep Flask`

## Создание Web App

- [ ] Открыт раздел "Web"
- [ ] Нажато "Add a new web app"
- [ ] Выбрано "Manual configuration"
- [ ] Выбран Python 3.10
- [ ] Записан URL: `https://USERNAME.pythonanywhere.com`

## Настройка WSGI

- [ ] Открыт WSGI configuration file
- [ ] Удалено старое содержимое
- [ ] Вставлен код:
```python
import sys
import os

# ЗАМЕНИ USERNAME на свой!
path = '/home/USERNAME/cilibrary/backend'
if path not in sys.path:
    sys.path.append(path)

# Секретный ключ (сгенерируй новый!)
os.environ['JWT_SECRET_KEY'] = 'ТВОЙ_СЕКРЕТНЫЙ_КЛЮЧ_ЗДЕСЬ'

from app import app as application
```
- [ ] Заменен USERNAME на реальный
- [ ] Вставлен секретный ключ
- [ ] Сохранен файл

## Инициализация БД

- [ ] В консоли Bash выполнено:
```bash
cd ~/cilibrary/backend
python3
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
...     print("БД создана!")
>>> exit()
```
- [ ] Проверено создание файла `cilibrary.db`

## Добавление тестовых данных (опционально)

- [ ] Выполнено: `python3 seed_data.py`
- [ ] Проверено: игры добавлены

## Первый запуск

- [ ] В разделе "Web" нажата кнопка "Reload"
- [ ] Открыт URL: `https://USERNAME.pythonanywhere.com`
- [ ] Проверен Error log (должен быть пустым)

## Тестирование API

- [ ] Тест регистрации:
```bash
curl -X POST https://USERNAME.pythonanywhere.com/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"test123"}'
```

- [ ] Тест входа админа:
```bash
curl -X POST https://USERNAME.pythonanywhere.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"Kayzee","password":"admin123"}'
```

- [ ] Получен токен в ответе
- [ ] Тест получения игр (с токеном)

## Настройка frontend

- [ ] В C++ коде изменен API URL на `https://USERNAME.pythonanywhere.com`
- [ ] Пересобран frontend
- [ ] Протестировано подключение

## Безопасность

- [ ] Секретный ключ НЕ в Git
- [ ] Пароль админа изменен (опционально)
- [ ] CORS настроен правильно
- [ ] HTTPS работает (автоматически на PythonAnywhere)

## Мониторинг

- [ ] Добавлена закладка на Error log
- [ ] Добавлена закладка на Server log
- [ ] Настроены уведомления (опционально)

## Документация

- [ ] README.md обновлен с URL API
- [ ] Команда знает, где найти логи
- [ ] Записан пароль от PythonAnywhere в безопасное место

## После деплоя

- [ ] API доступен по HTTPS
- [ ] Регистрация работает
- [ ] Вход работает
- [ ] Игры отображаются
- [ ] Админ-панель доступна для Kayzee
- [ ] Frontend подключается к API

## Обслуживание

- [ ] Настроено напоминание о продлении через 3 месяца
- [ ] Записана процедура обновления кода:
```bash
cd ~/cilibrary
git pull
# Reload в Web панели
```

## Troubleshooting

Если что-то не работает:

1. **Проверь Error log** в разделе Web
2. **Проверь WSGI файл** (правильный путь?)
3. **Проверь зависимости**: `pip3 list`
4. **Проверь БД**: `ls -la ~/cilibrary/backend/*.db`
5. **Перезагрузи** Web app
6. **Проверь консоль** браузера (CORS ошибки?)

## Полезные ссылки

- [ ] Сохранена ссылка на PythonAnywhere dashboard
- [ ] Сохранена ссылка на GitHub репозиторий
- [ ] Сохранена ссылка на API: `https://USERNAME.pythonanywhere.com`

---

## 🎉 Готово!

Если все пункты отмечены - твой API работает в production!

**Следующие шаги:**
1. Поделись ссылкой с командой
2. Обнови frontend с production URL
3. Добавь свои игры через API
4. Наслаждайся бесплатным хостингом! 🚀
