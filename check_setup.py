"""
Проверка настройки проекта
Запусти перед деплоем: python check_setup.py
"""
import os
import sys

def check_file(filepath, description):
    """Проверка наличия файла"""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description} не найден: {filepath}")
        return False

def check_imports():
    """Проверка установленных пакетов"""
    print("\n📦 Проверка зависимостей...")
    required = [
        'flask',
        'flask_cors',
        'flask_sqlalchemy',
        'flask_jwt_extended',
        'werkzeug'
    ]
    
    all_ok = True
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} не установлен")
            all_ok = False
    
    return all_ok

def check_app():
    """Проверка запуска приложения"""
    print("\n🔧 Проверка приложения...")
    try:
        from app import app, db
        from models import User, Game
        
        with app.app_context():
            db.create_all()
            
            # Проверяем админа
            admin = User.query.filter_by(username='Kayzee').first()
            if admin:
                print("✅ Админ Kayzee создан")
            else:
                print("⚠️  Админ Kayzee будет создан при первом запуске")
            
            print(f"✅ База данных работает")
            print(f"   Пользователей: {User.query.count()}")
            print(f"   Игр: {Game.query.count()}")
        
        return True
    except Exception as e:
        print(f"❌ Ошибка при проверке приложения: {e}")
        return False

def main():
    print("=" * 50)
    print("🔍 Проверка настройки CiLibrary Backend")
    print("=" * 50)
    
    # Проверка файлов
    print("\n📁 Проверка файлов...")
    files_ok = all([
        check_file('app.py', 'Основное приложение'),
        check_file('models.py', 'Модели БД'),
        check_file('requirements.txt', 'Зависимости'),
        check_file('wsgi.py', 'WSGI файл для PythonAnywhere'),
        check_file('DEPLOY.md', 'Инструкция по деплою'),
    ])
    
    # Проверка зависимостей
    imports_ok = check_imports()
    
    # Проверка приложения
    app_ok = check_app()
    
    # Итоги
    print("\n" + "=" * 50)
    if files_ok and imports_ok and app_ok:
        print("✅ Всё готово к работе!")
        print("\n📝 Следующие шаги:")
        print("   1. Локально: python app.py")
        print("   2. Тесты: python test_api.py")
        print("   3. Деплой: читай DEPLOY.md")
    else:
        print("❌ Есть проблемы, исправь их перед запуском")
        if not imports_ok:
            print("\n💡 Установи зависимости: pip install -r requirements.txt")
    print("=" * 50)

if __name__ == "__main__":
    main()
