"""
Скрипт для добавления тестовых данных в БД
Запусти: python seed_data.py
"""
from app import app, db
from models import User, Game
from datetime import datetime

def seed_database():
    with app.app_context():
        print("🌱 Добавление тестовых данных...")
        
        # Проверяем, есть ли уже данные
        if Game.query.count() > 0:
            print("⚠️  База уже содержит игры. Очистить? (y/n)")
            if input().lower() == 'y':
                Game.query.delete()
                db.session.commit()
            else:
                print("❌ Отменено")
                return
        
        # Получаем админа Kayzee
        admin = User.query.filter_by(username='Kayzee').first()
        if not admin:
            print("❌ Админ Kayzee не найден. Запусти сервер сначала.")
            return
        
        # Тестовые игры с бесплатными изображениями
        test_games = [
            {
                "title": "Space Adventure",
                "executable_name": "space_adventure.exe",
                "github_repo": "https://github.com/example/space-adventure",
                "cover_image": "https://picsum.photos/seed/game1/300/400",
                "status": "approved"
            },
            {
                "title": "Pixel Platformer",
                "executable_name": "platformer.exe",
                "github_repo": "https://github.com/example/platformer",
                "cover_image": "https://picsum.photos/seed/game2/300/400",
                "status": "approved"
            },
            {
                "title": "Racing Simulator",
                "executable_name": "racing.exe",
                "github_repo": "https://github.com/example/racing",
                "cover_image": "https://picsum.photos/seed/game3/300/400",
                "status": "approved"
            },
            {
                "title": "RPG Quest",
                "executable_name": "rpg_quest.exe",
                "github_repo": "https://github.com/example/rpg",
                "cover_image": "https://picsum.photos/seed/game4/300/400",
                "status": "approved"
            },
            {
                "title": "Puzzle Master",
                "executable_name": "puzzle.exe",
                "github_repo": "https://github.com/example/puzzle",
                "cover_image": "https://picsum.photos/seed/game5/300/400",
                "status": "pending"
            }
        ]
        
        for game_data in test_games:
            game = Game(
                title=game_data["title"],
                executable_name=game_data["executable_name"],
                github_repo=game_data["github_repo"],
                cover_image=game_data["cover_image"],
                publisher_id=admin.id,
                status=game_data["status"],
                approved_at=datetime.utcnow() if game_data["status"] == "approved" else None
            )
            db.session.add(game)
            print(f"✅ Добавлена игра: {game_data['title']}")
        
        db.session.commit()
        print(f"\n🎉 Добавлено {len(test_games)} тестовых игр!")

if __name__ == "__main__":
    seed_database()
