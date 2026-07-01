from flask import Flask, jsonify, request, render_template, redirect
from flask_cors import CORS
from flask_migrate import Migrate
from config import Config
from models import db, User, Admin, EmergencyContact, Hotel, Homestay, TourGroup, Trip, UserTourSignup, Favorite, Message, SystemSetting
import hashlib
import uuid
import jwt
import datetime
import requests

app = Flask(__name__)
app.config.from_object(Config)

CORS(app, resources={r"/api/*": {"origins": "*"}})

SECRET_KEY = 'anxinyou_jwt_secret_key_2026'
WX_APP_ID = 'your-app-id'
WX_APP_SECRET = 'your-app-secret'

db.init_app(app)
migrate = Migrate(app, db)

app.secret_key = SECRET_KEY
app.config['JSON_AS_ASCII'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

@app.before_request
def before_request():
    if request.method in ['POST', 'PUT']:
        if request.data:
            request.data = request.data.decode('utf-8')

@app.after_request
def after_request(response):
    if request.path.startswith('/api/'):
        response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response


@app.route('/')
def index():
    return jsonify({'message': '欢迎使用安心游老年旅游平台API', 'version': '1.0.0'})


@app.route('/test-db', methods=['GET'])
def test_db():
    try:
        from sqlalchemy import text
        with app.app_context():
            db.session.execute(text('SELECT 1'))
            db.session.commit()
        return jsonify({'message': '数据库连接成功！'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/login', methods=['POST'])
def login():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    code = data.get('code')
    if not code:
        return jsonify({'success': False, 'message': '缺少登录凭证'}), 400
    
    wx_url = f"https://api.weixin.qq.com/sns/jscode2session?appid={WX_APP_ID}&secret={WX_APP_SECRET}&js_code={code}&grant_type=authorization_code"
    
    try:
        response = requests.get(wx_url, timeout=5)
        wx_data = response.json()
        
        if "errcode" in wx_data and wx_data["errcode"] != 0:
            return jsonify({'success': False, 'message': '微信登录失败', 'error': wx_data.get('errmsg', '未知错误')}), 400
        
        openid = wx_data.get('openid')
        session_key = wx_data.get('session_key')
        
        if not openid:
            return jsonify({'success': False, 'message': '获取用户标识失败'}), 400
        
        user = User.query.filter_by(openid=openid).first()
        
        if not user:
            nickname = data.get('nickname', '微信用户')
            avatar_url = data.get('avatar_url', '')
            user = User(
                openid=openid,
                nickname=nickname,
                avatar_url=avatar_url
            )
            db.session.add(user)
            db.session.commit()
        
        token = jwt.encode({
            'user_id': user.id,
            'openid': openid,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, SECRET_KEY, algorithm='HS256')
        
        return jsonify({
            'success': True,
            'message': '登录成功',
            'token': token,
            'user': user.to_dict()
        })
    
    except requests.exceptions.RequestException as e:
        return jsonify({'success': False, 'message': '网络请求失败', 'error': str(e)}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': '登录失败', 'error': str(e)}), 500


@app.route('/api/login/test', methods=['POST'])
def test_login():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    wang_openid = 'oGHI345jk1678'
    
    user = User.query.filter_by(openid=wang_openid).first()
    
    if not user:
        user = User(
            openid=wang_openid,
            nickname='王叔叔',
            avatar_url='https://example.com/avatar3.jpg',
            phone='13711223344',
            age=58,
            health_status='糖尿病',
            walking_distance=2500,
            rest_frequency=3
        )
        db.session.add(user)
        db.session.commit()
    
    token = jwt.encode({
        'user_id': user.id,
        'openid': wang_openid,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }, SECRET_KEY, algorithm='HS256')
    
    return jsonify({
        'success': True,
        'message': '登录成功',
        'token': token,
        'user': user.to_dict()
    })


@app.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify({'users': [user.to_dict() for user in users]})


@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())


@app.route('/api/users', methods=['POST'])
def create_user():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    user = User(
        openid=data.get('openid'),
        nickname=data.get('nickname'),
        avatar_url=data.get('avatar_url'),
        phone=data.get('phone'),
        age=data.get('age'),
        health_status=data.get('health_status'),
        walking_distance=data.get('walking_distance', 500),
        rest_frequency=data.get('rest_frequency', 30)
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201


@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}
    print(f"Received data: {data}")

    if 'nickname' in data:
        user.nickname = data['nickname']
    if 'avatar_url' in data:
        user.avatar_url = data['avatar_url']
    if 'phone' in data:
        user.phone = data['phone']
    if 'age' in data:
        user.age = data['age']
    if 'health_status' in data:
        user.health_status = data['health_status']
    if 'walking_distance' in data:
        user.walking_distance = data['walking_distance']
    if 'rest_frequency' in data:
        user.rest_frequency = data['rest_frequency']

    db.session.commit()
    
    response = jsonify(user.to_dict())
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response


@app.route('/api/hotels', methods=['GET'])
def get_hotels():
    hotels = Hotel.query.all()
    return jsonify({'hotels': [hotel.to_dict() for hotel in hotels]})


@app.route('/api/hotels/<int:hotel_id>', methods=['GET'])
def get_hotel(hotel_id):
    hotel = Hotel.query.get_or_404(hotel_id)
    return jsonify(hotel.to_dict())


@app.route('/api/hotels', methods=['POST'])
def create_hotel():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    hotel = Hotel(
        name=data.get('name'),
        address=data.get('address'),
        city=data.get('city'),
        phone=data.get('phone'),
        price_per_night=data.get('price_per_night'),
        rating=data.get('rating', 0.0),
        elderly_friendly=data.get('elderly_friendly', True),
        facilities=data.get('facilities'),
        images=data.get('images'),
        description=data.get('description')
    )
    db.session.add(hotel)
    db.session.commit()
    return jsonify(hotel.to_dict()), 201


@app.route('/api/tour-groups', methods=['GET'])
def get_tour_groups():
    tour_groups = TourGroup.query.all()
    return jsonify({'tour_groups': [tg.to_dict() for tg in tour_groups]})


@app.route('/api/tour-groups/<int:tg_id>', methods=['GET'])
def get_tour_group(tg_id):
    tour_group = TourGroup.query.get_or_404(tg_id)
    return jsonify(tour_group.to_dict())


@app.route('/api/tour-groups', methods=['POST'])
def create_tour_group():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    from datetime import datetime
    tour_group = TourGroup(
        name=data.get('name'),
        destination=data.get('destination'),
        start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date(),
        duration=data.get('duration'),
        price=data.get('price'),
        max_capacity=data.get('max_capacity'),
        current_count=data.get('current_count', 0),
        description=data.get('description'),
        itinerary=data.get('itinerary'),
        images=data.get('images'),
        status=data.get('status', 'active')
    )
    db.session.add(tour_group)
    db.session.commit()
    return jsonify(tour_group.to_dict()), 201


@app.route('/api/emergency-contacts', methods=['GET'])
def get_emergency_contacts():
    user_id = request.args.get('user_id')
    if user_id:
        contacts = EmergencyContact.query.filter_by(user_id=user_id).all()
    else:
        contacts = EmergencyContact.query.all()
    return jsonify({'contacts': [c.to_dict() for c in contacts]})


@app.route('/api/emergency', methods=['GET'])
def get_emergency():
    try:
        contacts = EmergencyContact.query.all()
        result = []
        for contact in contacts:
            result.append({
                'id': contact.id,
                'user_id': contact.user_id,
                'name': contact.name,
                'phone': contact.phone,
                'relationship': contact.relationship,
                'is_default': contact.is_default,
                'created_at': contact.created_at.isoformat() if contact.created_at else None
            })
        return jsonify({'emergency_contacts': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/emergency-contacts', methods=['POST'])
def create_emergency_contact():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    contact = EmergencyContact(
        user_id=data.get('user_id'),
        name=data.get('name'),
        phone=data.get('phone'),
        relationship=data.get('relationship'),
        is_default=data.get('is_default', False)
    )
    db.session.add(contact)
    db.session.commit()
    return jsonify(contact.to_dict()), 201


@app.route('/api/emergency-contacts/<int:contact_id>', methods=['DELETE'])
def delete_emergency_contact(contact_id):
    contact = EmergencyContact.query.get_or_404(contact_id)
    db.session.delete(contact)
    db.session.commit()
    return jsonify({'message': '删除成功'}), 200


@app.route('/api/trips', methods=['GET'])
def get_trips():
    user_id = request.args.get('user_id')
    if user_id:
        trips = Trip.query.filter_by(user_id=user_id).all()
    else:
        trips = Trip.query.all()
    return jsonify({'trips': [t.to_dict() for t in trips]})


@app.route('/api/trips/<int:trip_id>', methods=['GET'])
def get_trip(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    return jsonify(trip.to_dict())


@app.route('/api/trips', methods=['POST'])
def create_trip():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    from datetime import datetime
    trip = Trip(
        user_id=data.get('user_id'),
        origin=data.get('origin'),
        destination=data.get('destination'),
        start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date(),
        end_date=datetime.strptime(data.get('end_date'), '%Y-%m-%d').date(),
        route_details=data.get('route_details'),
        status=data.get('status', 'pending')
    )
    db.session.add(trip)
    db.session.commit()
    return jsonify(trip.to_dict()), 201


@app.route('/api/signups', methods=['GET'])
def get_signups():
    user_id = request.args.get('user_id')
    if user_id:
        signups = UserTourSignup.query.filter_by(user_id=user_id).all()
    else:
        signups = UserTourSignup.query.all()
    return jsonify({'signups': [s.to_dict() for s in signups]})


@app.route('/api/signups', methods=['POST'])
def create_signup():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    signup = UserTourSignup(
        user_id=data.get('user_id'),
        tour_group_id=data.get('tour_group_id'),
        status=data.get('status', 'pending')
    )
    db.session.add(signup)
    db.session.commit()
    return jsonify(signup.to_dict()), 201


@app.route('/api/signups/<int:signup_id>', methods=['PUT'])
def update_signup(signup_id):
    signup = UserTourSignup.query.get_or_404(signup_id)
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()

    if 'status' in data:
        signup.status = data['status']

    db.session.commit()
    return jsonify(signup.to_dict())


@app.route('/api/favorites', methods=['GET'])
def get_favorites():
    user_id = request.args.get('user_id')
    if user_id:
        favorites = Favorite.query.filter_by(user_id=user_id).all()
    else:
        favorites = Favorite.query.all()
    return jsonify({'favorites': [f.to_dict() for f in favorites]})


@app.route('/api/favorites', methods=['POST'])
def create_favorite():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    favorite = Favorite(
        user_id=data.get('user_id'),
        favorite_type=data.get('favorite_type', 'hotel'),
        favorite_id=data.get('favorite_id')
    )
    db.session.add(favorite)
    db.session.commit()
    return jsonify(favorite.to_dict()), 201


@app.route('/api/favorites', methods=['DELETE'])
def delete_favorite():
    user_id = request.args.get('user_id')
    favorite_type = request.args.get('favorite_type', 'hotel')
    favorite_id = request.args.get('favorite_id')
    
    if not user_id:
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        user_id = data.get('user_id')
        favorite_type = data.get('favorite_type', 'hotel')
        favorite_id = data.get('favorite_id')

    favorite = Favorite.query.filter_by(
        user_id=user_id,
        favorite_type=favorite_type,
        favorite_id=favorite_id
    ).first()

    if favorite:
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({'message': '取消收藏成功'}), 200
    else:
        return jsonify({'error': '收藏记录不存在'}), 404


@app.route('/api/messages', methods=['GET'])
def get_messages():
    user_id = request.args.get('user_id')
    is_broadcast = request.args.get('is_broadcast')

    if user_id:
        messages = Message.query.filter_by(receiver_id=user_id).all()
    elif is_broadcast == 'true':
        messages = Message.query.filter_by(is_broadcast=True).all()
    else:
        messages = Message.query.all()

    return jsonify({'messages': [m.to_dict() for m in messages]})


@app.route('/api/messages/<int:message_id>/read', methods=['PUT'])
def mark_message_read(message_id):
    message = Message.query.get_or_404(message_id)
    message.is_read = True
    db.session.commit()
    return jsonify(message.to_dict())


@app.route('/api/settings', methods=['GET'])
def get_settings():
    settings = SystemSetting.query.all()
    return jsonify({'settings': [s.to_dict() for s in settings]})


@app.route('/api/settings/<key>', methods=['GET'])
def get_setting(key):
    setting = SystemSetting.query.filter_by(setting_key=key).first()
    if setting:
        return jsonify(setting.to_dict())
    else:
        return jsonify({'error': '设置不存在'}), 404


@app.route('/api/admins', methods=['GET'])
def get_admins():
    admins = Admin.query.all()
    return jsonify({'admins': [admin.to_dict() for admin in admins]})


@app.route('/api/admins/login', methods=['POST'])
def api_admin_login():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    username = data.get('username')
    password = data.get('password')
    
    admin = Admin.query.filter_by(username=username).first()
    password_md5 = hashlib.md5(password.encode()).hexdigest()
    if admin and (admin.password_hash == password_md5 or admin.password_hash == password):
        token = jwt.encode({
            'admin_id': admin.id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, SECRET_KEY, algorithm='HS256')
        return jsonify({
            'success': True,
            'message': '登录成功',
            'token': token,
            'admin': admin.to_dict()
        })
    else:
        return jsonify({'success': False, 'message': '用户名或密码错误'}), 401


@app.route('/api/favorites/add', methods=['POST'])
def add_favorite():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    user_id = data.get('user_id')
    favorite_type = data.get('favorite_type', 'hotel')
    favorite_id = data.get('favorite_id')
    
    if not user_id:
        return jsonify({'success': False, 'message': '缺少用户ID'}), 400
    
    if not favorite_id:
        return jsonify({'success': False, 'message': '缺少收藏项目ID'}), 400
    
    try:
        user_id = int(user_id)
        favorite_id = int(favorite_id)
    except:
        return jsonify({'success': False, 'message': '参数格式错误'}), 400
    
    existing = Favorite.query.filter_by(user_id=user_id, favorite_type=favorite_type, favorite_id=favorite_id).first()
    if existing:
        return jsonify({'success': False, 'message': '已收藏该项目'}), 400
    
    favorite = Favorite(user_id=user_id, favorite_type=favorite_type, favorite_id=favorite_id)
    db.session.add(favorite)
    db.session.commit()
    return jsonify({'success': True, 'favorite': favorite.to_dict()}), 201


@app.route('/api/messages/send', methods=['POST'])
def send_message():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    title = data.get('title')
    content = data.get('content')
    sender_id = data.get('sender_id')
    receiver_id = data.get('receiver_id')
    is_broadcast = data.get('is_broadcast', False)
    
    message = Message(
        title=title,
        content=content,
        sender_id=sender_id,
        receiver_id=receiver_id,
        is_broadcast=is_broadcast
    )
    db.session.add(message)
    db.session.commit()
    return jsonify({'success': True, 'message': message.to_dict()}), 201


@app.route('/api/system-settings', methods=['GET'])
def get_system_settings():
    settings = SystemSetting.query.all()
    result = {}
    for setting in settings:
        result[setting.setting_key] = setting.setting_value
    return jsonify({'system_settings': result})


@app.route('/api/tour-groups/join', methods=['POST'])
def join_tour_group():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    user_id = data.get('user_id')
    tour_group_id = data.get('tour_group_id')
    
    existing = UserTourSignup.query.filter_by(user_id=user_id, tour_group_id=tour_group_id).first()
    if existing:
        return jsonify({'success': False, 'message': '您已报名该旅游团'}), 400
    
    tour_group = TourGroup.query.get(tour_group_id)
    if not tour_group:
        return jsonify({'success': False, 'message': '旅游团不存在'}), 404
    
    if tour_group.current_count >= tour_group.max_capacity:
        return jsonify({'success': False, 'message': '该旅游团已满员'}), 400
    
    signup = UserTourSignup(user_id=user_id, tour_group_id=tour_group_id)
    tour_group.current_count += 1
    
    db.session.add(signup)
    db.session.commit()
    return jsonify({'success': True, 'signup': signup.to_dict()}), 201


@app.route('/api/trips/book', methods=['POST'])
def book_trip():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    from datetime import datetime
    trip = Trip(
        user_id=data.get('user_id'),
        origin=data.get('origin'),
        destination=data.get('destination'),
        start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date(),
        end_date=datetime.strptime(data.get('end_date'), '%Y-%m-%d').date(),
        route_details=data.get('route_details'),
        status='booked'
    )
    db.session.add(trip)
    db.session.commit()
    return jsonify({'success': True, 'trip': trip.to_dict()}), 201


@app.route('/api/user-tour-signups', methods=['GET'])
def get_user_tour_signups():
    user_id = request.args.get('user_id')
    if user_id:
        signups = UserTourSignup.query.filter_by(user_id=user_id).all()
    else:
        signups = UserTourSignup.query.all()
    return jsonify({'user_tour_signups': [s.to_dict() for s in signups]})


@app.route('/api/user-tour-signups/cancel', methods=['POST'])
def cancel_tour_signup():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    signup_id = data.get('signup_id')
    
    signup = UserTourSignup.query.get(signup_id)
    if not signup:
        return jsonify({'success': False, 'message': '报名记录不存在'}), 404
    
    tour_group = TourGroup.query.get(signup.tour_group_id)
    if tour_group:
        tour_group.current_count = max(0, tour_group.current_count - 1)
    
    db.session.delete(signup)
    db.session.commit()
    return jsonify({'success': True, 'message': '取消报名成功'}), 200


@app.route('/api/users/register', methods=['POST'])
def user_register():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    if User.query.filter_by(openid=data.get('openid')).first():
        return jsonify({'success': False, 'message': '该用户已存在'}), 400
    
    if User.query.filter_by(phone=data.get('phone')).first():
        return jsonify({'success': False, 'message': '该手机号已被注册'}), 400
    
    user = User(
        openid=data.get('openid'),
        nickname=data.get('nickname'),
        avatar_url=data.get('avatar_url'),
        phone=data.get('phone'),
        age=data.get('age'),
        health_status=data.get('health_status'),
        walking_distance=data.get('walking_distance', 500),
        rest_frequency=data.get('rest_frequency', 30)
    )
    db.session.add(user)
    db.session.commit()
    
    token = str(uuid.uuid4())
    return jsonify({
        'success': True,
        'message': '注册成功',
        'user': user.to_dict(),
        'token': token
    }), 201


@app.route('/api/users/login', methods=['POST'])
def user_login():
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    code = data.get('code')
    nickname = data.get('nickname')
    avatar_url = data.get('avatar_url')
    
    if not code:
        return jsonify({'success': False, 'message': '缺少登录凭证'}), 400
    
    openid = get_openid_from_code(code)
    
    if not openid:
        return jsonify({'success': False, 'message': '获取用户标识失败'}), 400
    
    user = User.query.filter_by(openid=openid).first()
    if user:
        if nickname and nickname != user.nickname:
            user.nickname = nickname
        if avatar_url and avatar_url != user.avatar_url:
            user.avatar_url = avatar_url
        db.session.commit()
        
        token = str(uuid.uuid4())
        return jsonify({
            'success': True,
            'message': '登录成功',
            'user': user.to_dict(),
            'token': token
        })
    else:
        return jsonify({'success': False, 'message': '用户不存在，请先注册'}), 401


def get_openid_from_code(code):
    import requests
    
    appid = 'wx1234567890123456'
    secret = 'your_app_secret_here'
    
    try:
        url = f'https://api.weixin.qq.com/sns/jscode2session?appid={appid}&secret={secret}&js_code={code}&grant_type=authorization_code'
        response = requests.get(url)
        data = response.json()
        
        if 'openid' in data:
            return data['openid']
        else:
            return get_test_openid()
    except Exception as e:
        print(f'微信接口调用失败: {e}')
        return get_test_openid()


def get_test_openid():
    import random
    test_openids = ['oABC123def456', 'oDEF789ghi012', 'oGHI345jk1678']
    return random.choice(test_openids)


@app.route('/api/users/profile', methods=['GET'])
def get_user_profile():
    user_id = request.args.get('user_id')
    if not user_id:
        return jsonify({'success': False, 'message': '缺少用户ID'}), 400
    
    user = User.query.get(user_id)
    if user:
        return jsonify({'success': True, 'user': user.to_dict()})
    else:
        return jsonify({'success': False, 'message': '用户不存在'}), 404


@app.route('/api/system-info', methods=['GET'])
def get_system_info():
    return jsonify({
        'site_name': '安心游老年旅游平台',
        'contact_phone': '400-888-8888',
        'version': '1.0.0',
        'elderly_default_walking_distance': '500',
        'booking_deadline_days': '7'
    })


@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'GET':
        return render_template('admin/login.html')
    
    data = {}
    if request.is_json:
        data = request.get_json()
    else:
        data = request.form.to_dict()
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'success': False, 'message': '用户名或密码不能为空'}), 400
    
    admin = Admin.query.filter_by(username=username).first()
    if admin:
        password_md5 = hashlib.md5(password.encode()).hexdigest()
        if admin.password_hash == password_md5 or admin.password_hash == password:
            token = jwt.encode({
                'admin_id': admin.id,
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
            }, SECRET_KEY, algorithm='HS256')
            return jsonify({'success': True, 'token': token})
        else:
            return jsonify({'success': False, 'message': '用户名或密码错误'}), 401
    else:
        return jsonify({'success': False, 'message': '用户名不存在'}), 404
    
    return jsonify({'success': False, 'message': '用户名或密码错误'}), 401


@app.route('/admin/dashboard', methods=['GET'])
def admin_dashboard():
    return render_template('admin/dashboard.html')


@app.route('/admin/validate-token', methods=['GET'])
def validate_admin_token():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({'success': True}), 200
    except jwt.ExpiredSignatureError:
        return jsonify({'success': False, 'message': 'Token已过期'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'success': False, 'message': '无效的Token'}), 401
    except Exception as e:
        return jsonify({'success': False, 'message': '验证失败'}), 401


@app.route('/admin/emergency-contacts', methods=['GET'])
def get_admin_emergency_contacts():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        contacts = EmergencyContact.query.all()
        result = []
        for contact in contacts:
            user = User.query.get(contact.user_id)
            result.append({
                'id': contact.id,
                'user_id': contact.user_id,
                'user_nickname': user.nickname if user else '未知用户',
                'name': contact.name,
                'phone': contact.phone,
                'relationship': contact.relationship,
                'is_default': contact.is_default,
                'created_at': contact.created_at.isoformat() if contact.created_at else None
            })
        return jsonify({'contacts': result})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/emergency-contacts', methods=['POST'])
def add_admin_emergency_contact():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        contact = EmergencyContact(
            user_id=data.get('user_id'),
            name=data.get('name'),
            phone=data.get('phone'),
            relationship=data.get('relationship'),
            is_default=data.get('is_default', False)
        )
        db.session.add(contact)
        db.session.commit()
        return jsonify(contact.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/emergency-contacts/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def admin_contact_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        contact = EmergencyContact.query.get_or_404(id)
        
        if request.method == 'GET':
            user = User.query.get(contact.user_id)
            return jsonify({
                'id': contact.id,
                'user_id': contact.user_id,
                'user_nickname': user.nickname if user else '未知用户',
                'name': contact.name,
                'phone': contact.phone,
                'relationship': contact.relationship,
                'is_default': contact.is_default,
                'created_at': contact.created_at.isoformat() if contact.created_at else None
            })
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            contact.user_id = data.get('user_id', contact.user_id)
            contact.name = data.get('name', contact.name)
            contact.phone = data.get('phone', contact.phone)
            contact.relationship = data.get('relationship', contact.relationship)
            contact.is_default = data.get('is_default', contact.is_default)
            db.session.commit()
            return jsonify(contact.to_dict())
        
        if request.method == 'DELETE':
            db.session.delete(contact)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/hotels', methods=['GET'])
def get_admin_hotels():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        hotels = Hotel.query.all()
        return jsonify({'hotels': [h.to_dict() for h in hotels]})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/homestays', methods=['GET'])
def get_admin_homestays():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        homestays = Homestay.query.all()
        return jsonify({'homestays': [h.to_dict() for h in homestays]})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/homestays', methods=['POST'])
def add_admin_homestay():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        homestay = Homestay(
            name=data.get('name'),
            city=data.get('city'),
            address=data.get('address'),
            phone=data.get('phone'),
            price_per_night=data.get('price_per_night'),
            rating=data.get('rating', 0),
            elderly_friendly=data.get('elderly_friendly', True),
            distance=data.get('distance'),
            host=data.get('host'),
            feature=data.get('feature'),
            facilities=data.get('facilities'),
            description=data.get('description')
        )
        db.session.add(homestay)
        db.session.commit()
        return jsonify(homestay.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/homestays/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def admin_homestay_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        homestay = Homestay.query.get_or_404(id)
        
        if request.method == 'GET':
            return jsonify(homestay.to_dict())
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            homestay.name = data.get('name', homestay.name)
            homestay.city = data.get('city', homestay.city)
            homestay.address = data.get('address', homestay.address)
            homestay.phone = data.get('phone', homestay.phone)
            homestay.price_per_night = data.get('price_per_night', homestay.price_per_night)
            homestay.rating = data.get('rating', homestay.rating)
            homestay.elderly_friendly = data.get('elderly_friendly', homestay.elderly_friendly)
            homestay.distance = data.get('distance', homestay.distance)
            homestay.host = data.get('host', homestay.host)
            homestay.feature = data.get('feature', homestay.feature)
            homestay.facilities = data.get('facilities', homestay.facilities)
            homestay.description = data.get('description', homestay.description)
            db.session.commit()
            return jsonify(homestay.to_dict())
        
        if request.method == 'DELETE':
            db.session.delete(homestay)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/hotels', methods=['POST'])
def add_admin_hotel():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        hotel = Hotel(
            name=data.get('name'),
            address=data.get('address'),
            city=data.get('city'),
            phone=data.get('phone'),
            price_per_night=data.get('price_per_night'),
            rating=data.get('rating', 0),
            elderly_friendly=data.get('elderly_friendly', True),
            facilities=data.get('facilities'),
            description=data.get('description')
        )
        db.session.add(hotel)
        db.session.commit()
        return jsonify(hotel.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/hotels/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def admin_hotel_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        hotel = Hotel.query.get_or_404(id)
        
        if request.method == 'GET':
            return jsonify(hotel.to_dict())
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            hotel.name = data.get('name', hotel.name)
            hotel.address = data.get('address', hotel.address)
            hotel.city = data.get('city', hotel.city)
            hotel.phone = data.get('phone', hotel.phone)
            hotel.price_per_night = data.get('price_per_night', hotel.price_per_night)
            hotel.rating = data.get('rating', hotel.rating)
            hotel.elderly_friendly = data.get('elderly_friendly', hotel.elderly_friendly)
            hotel.facilities = data.get('facilities', hotel.facilities)
            hotel.description = data.get('description', hotel.description)
            db.session.commit()
            return jsonify(hotel.to_dict())
        
        if request.method == 'DELETE':
            db.session.delete(hotel)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/tour-groups', methods=['GET'])
def get_admin_tour_groups():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        tour_groups = TourGroup.query.all()
        return jsonify({'tour_groups': [tg.to_dict() for tg in tour_groups]})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/tour-groups', methods=['POST'])
def add_admin_tour_group():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        from datetime import datetime
        tour_group = TourGroup(
            name=data.get('name'),
            destination=data.get('destination'),
            start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date(),
            duration=data.get('duration'),
            price=data.get('price'),
            max_capacity=data.get('max_capacity'),
            description=data.get('description'),
            itinerary=data.get('itinerary'),
            status=data.get('status', 'active')
        )
        db.session.add(tour_group)
        db.session.commit()
        return jsonify(tour_group.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/tour-groups/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def admin_tour_group_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        tour_group = TourGroup.query.get_or_404(id)
        
        if request.method == 'GET':
            return jsonify(tour_group.to_dict())
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            tour_group.name = data.get('name', tour_group.name)
            tour_group.destination = data.get('destination', tour_group.destination)
            if 'start_date' in data:
                from datetime import datetime
                tour_group.start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
            tour_group.duration = data.get('duration', tour_group.duration)
            tour_group.price = data.get('price', tour_group.price)
            tour_group.max_capacity = data.get('max_capacity', tour_group.max_capacity)
            tour_group.description = data.get('description', tour_group.description)
            tour_group.itinerary = data.get('itinerary', tour_group.itinerary)
            tour_group.status = data.get('status', tour_group.status)
            db.session.commit()
            return jsonify(tour_group.to_dict())
        
        if request.method == 'DELETE':
            db.session.delete(tour_group)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/trips', methods=['GET'])
def get_admin_trips():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        trips = Trip.query.all()
        result = []
        for trip in trips:
            user = User.query.get(trip.user_id)
            result.append({
                'id': trip.id,
                'user_id': trip.user_id,
                'user_nickname': user.nickname if user else '未知用户',
                'origin': trip.origin,
                'destination': trip.destination,
                'start_date': trip.start_date.isoformat() if trip.start_date else None,
                'end_date': trip.end_date.isoformat() if trip.end_date else None,
                'status': trip.status
            })
        return jsonify({'trips': result})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/trips/<int:id>', methods=['DELETE'])
def delete_admin_trip(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        trip = Trip.query.get_or_404(id)
        db.session.delete(trip)
        db.session.commit()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/signups', methods=['GET'])
def get_admin_signups():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        signups = UserTourSignup.query.all()
        result = []
        for signup in signups:
            user = User.query.get(signup.user_id)
            tour_group = TourGroup.query.get(signup.tour_group_id)
            result.append({
                'id': signup.id,
                'user_id': signup.user_id,
                'user_nickname': user.nickname if user else '未知用户',
                'tour_group_id': signup.tour_group_id,
                'tour_name': tour_group.name if tour_group else '未知旅游团',
                'status': signup.status,
                'sign_up_time': signup.sign_up_time.isoformat() if signup.sign_up_time else None
            })
        return jsonify({'signups': result})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/signups/<int:id>', methods=['PUT', 'DELETE'])
def admin_signup_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        signup = UserTourSignup.query.get_or_404(id)
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            signup.status = data.get('status', signup.status)
            db.session.commit()
            return jsonify(signup.to_dict())
        
        if request.method == 'DELETE':
            tour_group = TourGroup.query.get(signup.tour_group_id)
            if tour_group:
                tour_group.current_count = max(0, tour_group.current_count - 1)
            db.session.delete(signup)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/favorites', methods=['GET'])
def get_admin_favorites():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        favorites = Favorite.query.all()
        result = []
        for fav in favorites:
            user = User.query.get(fav.user_id)
            result.append({
                'id': fav.id,
                'user_id': fav.user_id,
                'user_nickname': user.nickname if user else '未知用户',
                'favorite_type': fav.favorite_type,
                'favorite_id': fav.favorite_id,
                'created_at': fav.created_at.isoformat() if fav.created_at else None
            })
        return jsonify({'favorites': result})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/favorites/<int:id>', methods=['DELETE'])
def delete_admin_favorite(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        favorite = Favorite.query.get_or_404(id)
        db.session.delete(favorite)
        db.session.commit()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/messages', methods=['GET'])
def get_admin_messages():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        messages = Message.query.all()
        return jsonify({'messages': [m.to_dict() for m in messages]})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/messages', methods=['POST'])
def add_admin_message():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        message = Message(
            title=data.get('title'),
            content=data.get('content'),
            sender_id=1,
            is_broadcast=data.get('is_broadcast', False)
        )
        db.session.add(message)
        db.session.commit()
        return jsonify(message.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/messages/<int:id>', methods=['DELETE'])
def delete_admin_message(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        message = Message.query.get_or_404(id)
        db.session.delete(message)
        db.session.commit()
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/users', methods=['GET'])
def get_admin_users():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        users = User.query.all()
        return jsonify({'users': [u.to_dict() for u in users]})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/users', methods=['POST'])
def add_admin_user():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        data = {}
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form.to_dict()
        
        user = User(
            openid=str(uuid.uuid4()),
            nickname=data.get('nickname'),
            phone=data.get('phone'),
            age=data.get('age'),
            health_status=data.get('health_status'),
            walking_distance=data.get('walking_distance', 500),
            rest_frequency=data.get('rest_frequency', 30)
        )
        db.session.add(user)
        db.session.commit()
        return jsonify(user.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 401


@app.route('/admin/users/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def admin_user_detail(id):
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        user = User.query.get_or_404(id)
        
        if request.method == 'GET':
            return jsonify(user.to_dict())
        
        if request.method == 'PUT':
            data = {}
            if request.is_json:
                data = request.get_json()
            else:
                data = request.form.to_dict()
            
            user.nickname = data.get('nickname', user.nickname)
            user.phone = data.get('phone', user.phone)
            user.age = data.get('age', user.age)
            user.health_status = data.get('health_status', user.health_status)
            user.walking_distance = data.get('walking_distance', user.walking_distance)
            user.rest_frequency = data.get('rest_frequency', user.rest_frequency)
            db.session.commit()
            return jsonify(user.to_dict())
        
        if request.method == 'DELETE':
            db.session.delete(user)
            db.session.commit()
            return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


@app.route('/admin/operations', methods=['GET'])
def get_user_operations():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        operations = []
        return jsonify({'operations': operations})
    except Exception as e:
        return jsonify({'error': '未授权'}), 401


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)