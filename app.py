from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from models import db, User, Game, UserLibrary, PendingApproval
from datetime import datetime, timedelta
import os

app = Flask(__name__)

# Для PythonAnywhere используем абсолютный путь к БД
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'cilibrary.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)

# На бесплатном PythonAnywhere нет доступа к файловой системе для загрузки
# Используем URL изображений вместо загрузки файлов
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

CORS(app)
jwt = JWTManager(app)
db.init_app(app)

@app.before_request
def create_tables():
    db.create_all()
    # Создаем админа Kayzee если его нет
    if not User.query.filter_by(username='Kayzee').first():
        admin = User(username='Kayzee', email='kayzee@cilibrary.com', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()

# === AUTH ENDPOINTS ===
@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.json
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Имя пользователя уже занято'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email уже зарегистрирован'}), 400
    
    user = User(username=data['username'], email=data['email'])
    user.set_password(data['password'])
    db.session.add(user)
    db.session.commit()
    
    token = create_access_token(identity=user.id)
    return jsonify({'token': token, 'username': user.username, 'is_admin': user.is_admin}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data['username']).first()
    
    if not user or not user.check_password(data['password']):
        return jsonify({'error': 'Неверное имя пользователя или пароль'}), 401
    
    token = create_access_token(identity=user.id)
    return jsonify({'token': token, 'username': user.username, 'is_admin': user.is_admin}), 200

# === GAMES ENDPOINTS ===
@app.route('/api/games/recommendations', methods=['GET'])
@jwt_required()
def get_recommendations():
    games = Game.query.filter_by(status='approved').order_by(Game.approved_at.desc()).limit(20).all()
    return jsonify([{
        'id': g.id,
        'title': g.title,
        'cover_image': g.cover_image,
        'publisher': g.publisher.username
    } for g in games]), 200

@app.route('/api/games/publish', methods=['POST'])
@jwt_required()
def publish_game():
    user_id = get_jwt_identity()
    data = request.json
    
    # На бесплатном PythonAnywhere используем URL изображений
    # вместо загрузки файлов (например, из GitHub или imgur)
    if not data.get('cover_image_url'):
        return jsonify({'error': 'URL обложки обязателен'}), 400
    
    game = Game(
        title=data['title'],
        executable_name=data['executable_name'],
        github_repo=data['github_repo'],
        cover_image=data['cover_image_url'],  # Теперь это URL
        publisher_id=user_id,
        status='pending'
    )
    db.session.add(game)
    db.session.commit()
    
    # Создаем уведомление для админа
    approval = PendingApproval(game_id=game.id)
    db.session.add(approval)
    db.session.commit()
    
    return jsonify({'message': 'Игра отправлена на модерацию', 'game_id': game.id}), 201

# === LIBRARY ENDPOINTS ===
@app.route('/api/library', methods=['GET'])
@jwt_required()
def get_library():
    user_id = get_jwt_identity()
    entries = UserLibrary.query.filter_by(user_id=user_id).all()
    
    return jsonify([{
        'id': e.game.id,
        'title': e.game.title,
        'cover_image': e.game.cover_image,
        'executable_name': e.game.executable_name,
        'github_repo': e.game.github_repo,
        'is_installed': e.is_installed,
        'install_path': e.install_path
    } for e in entries]), 200

@app.route('/api/library/add/<int:game_id>', methods=['POST'])
@jwt_required()
def add_to_library(game_id):
    user_id = get_jwt_identity()
    
    if UserLibrary.query.filter_by(user_id=user_id, game_id=game_id).first():
        return jsonify({'error': 'Игра уже в библиотеке'}), 400
    
    entry = UserLibrary(user_id=user_id, game_id=game_id)
    db.session.add(entry)
    db.session.commit()
    
    return jsonify({'message': 'Игра добавлена в библиотеку'}), 201

@app.route('/api/library/update/<int:game_id>', methods=['PUT'])
@jwt_required()
def update_library_entry(game_id):
    user_id = get_jwt_identity()
    data = request.json
    
    entry = UserLibrary.query.filter_by(user_id=user_id, game_id=game_id).first()
    if not entry:
        return jsonify({'error': 'Игра не найдена в библиотеке'}), 404
    
    entry.is_installed = data.get('is_installed', entry.is_installed)
    entry.install_path = data.get('install_path', entry.install_path)
    db.session.commit()
    
    return jsonify({'message': 'Обновлено'}), 200

# === ADMIN ENDPOINTS ===
@app.route('/api/admin/pending', methods=['GET'])
@jwt_required()
def get_pending_approvals():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user.is_admin:
        return jsonify({'error': 'Доступ запрещен'}), 403
    
    approvals = PendingApproval.query.filter_by(is_read=False).all()
    return jsonify([{
        'id': a.id,
        'game_id': a.game_id,
        'title': Game.query.get(a.game_id).title,
        'publisher': Game.query.get(a.game_id).publisher.username,
        'created_at': a.created_at.isoformat()
    } for a in approvals]), 200

@app.route('/api/admin/approve/<int:game_id>', methods=['POST'])
@jwt_required()
def approve_game(game_id):
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user.is_admin:
        return jsonify({'error': 'Доступ запрещен'}), 403
    
    data = request.json
    game = Game.query.get(game_id)
    
    if data['action'] == 'approve':
        game.status = 'approved'
        game.approved_at = datetime.utcnow()
    else:
        game.status = 'rejected'
    
    game.admin_comment = data.get('comment', '')
    
    # Отмечаем уведомление как прочитанное
    approval = PendingApproval.query.filter_by(game_id=game_id).first()
    if approval:
        approval.is_read = True
    
    db.session.commit()
    
    return jsonify({'message': 'Решение принято'}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
