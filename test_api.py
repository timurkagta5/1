"""
Простой скрипт для тестирования API
Запусти: python test_api.py
"""
import requests
import json

# Измени на свой URL (локально или PythonAnywhere)
BASE_URL = "http://localhost:5000"
# BASE_URL = "https://YOUR_USERNAME.pythonanywhere.com"

def test_register():
    print("🔹 Тест регистрации...")
    response = requests.post(f"{BASE_URL}/api/auth/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "test123"
    })
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {response.json()}\n")
    return response.json().get('token')

def test_login():
    print("🔹 Тест входа (админ Kayzee)...")
    response = requests.post(f"{BASE_URL}/api/auth/login", json={
        "username": "Kayzee",
        "password": "admin123"
    })
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {response.json()}\n")
    return response.json().get('token')

def test_publish_game(token):
    print("🔹 Тест публикации игры...")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(f"{BASE_URL}/api/games/publish", 
        headers=headers,
        json={
            "title": "Тестовая игра",
            "executable_name": "game.exe",
            "github_repo": "https://github.com/user/game",
            "cover_image_url": "https://via.placeholder.com/300x400"
        }
    )
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {response.json()}\n")

def test_recommendations(token):
    print("🔹 Тест получения рекомендаций...")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/api/games/recommendations", headers=headers)
    print(f"Статус: {response.status_code}")
    print(f"Ответ: {response.json()}\n")

if __name__ == "__main__":
    print("=== Тестирование CiLibrary API ===\n")
    
    try:
        # Тест входа админа
        admin_token = test_login()
        
        # Тест регистрации нового пользователя
        user_token = test_register()
        
        # Тест публикации игры
        if user_token:
            test_publish_game(user_token)
        
        # Тест рекомендаций
        if admin_token:
            test_recommendations(admin_token)
        
        print("✅ Все тесты завершены!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Ошибка: Не удалось подключиться к серверу")
        print(f"Убедись, что сервер запущен на {BASE_URL}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")
