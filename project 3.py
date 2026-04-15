import bcrypt
import jwt
import datetime
from functools import wraps
from flask import request
import secrets

print(secrets.token_hex(32))


# Hash password
hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# Verify password
bcrypt.checkpw(password.encode('utf-8'), hashed_pw)

password = db.Column(db.String(255), nullable=False)

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    hashed_pw = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())

    user = User(
        name=data['name'],
        email=data['email'],
        password=hashed_pw.decode('utf-8')
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered"}), 201


SECRET_KEY = "85370b9bc023902596198fa96a9c5439adfc8b8333dd3e9308b23568e7a1137e"

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    user = User.query.filter_by(email=data['email']).first()

    if not user:
        return jsonify({"error": "User not found"}), 404

    if not bcrypt.checkpw(data['password'].encode('utf-8'), user.password.encode('utf-8')):
        return jsonify({"error": "Invalid credentials"}), 401

    token = jwt.encode({
        "user_id": user.id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }, SECRET_KEY, algorithm="HS256")

    return jsonify({"token": token})

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')

        if not token:
            return jsonify({"error": "Token missing"}), 401

        try:
            decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        except:
            return jsonify({"error": "Invalid or expired token"}), 401

        return f(decoded, *args, **kwargs)

    return decorated

@app.route('/protected', methods=['GET'])
@token_required
def protected(user_data):
    return jsonify({
        "message": "Access granted",
        "user": user_data
    })