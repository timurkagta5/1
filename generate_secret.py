"""
Генератор секретного ключа для JWT
Запусти: python generate_secret.py
"""
import secrets
import string

def generate_secret_key(length=64):
    """Генерирует криптографически стойкий секретный ключ"""
    alphabet = string.ascii_letters + string.digits + string.punctuation
    secret_key = ''.join(secrets.choice(alphabet) for _ in range(length))
    return secret_key

if __name__ == "__main__":
    print("🔐 Генератор секретного ключа для JWT\n")
    
    key = generate_secret_key()
    
    print("Твой новый секретный ключ:")
    print("=" * 70)
    print(key)
    print("=" * 70)
    
    print("\n📝 Как использовать:")
    print("\n1. Локально (.env файл):")
    print(f"   JWT_SECRET_KEY={key}")
    
    print("\n2. На PythonAnywhere (в WSGI файле):")
    print(f"   os.environ['JWT_SECRET_KEY'] = '{key}'")
    
    print("\n⚠️  ВАЖНО:")
    print("   - НЕ коммить этот ключ в Git!")
    print("   - Используй разные ключи для dev и production")
    print("   - Храни ключ в безопасном месте")
