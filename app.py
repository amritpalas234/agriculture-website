from flask import Flask, request, jsonify, send_from_directory
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, 'users.json')

app = Flask(__name__, static_folder=BASE_DIR, static_url_path='')

def load_users():
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'w') as f:
            json.dump({}, f, indent=2)
        return {}
    try:
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}

def save_users(users):
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=2)

@app.route('/')
def serve_home():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json() or {}
    email = data.get('email', '').strip().lower()
    password = data.get('password', '').strip()

    if not email or not password:
        return jsonify({'message': 'Email and password required'}), 400

    users = load_users()

    if email in users:
        return jsonify({'message': 'Email already registered'}), 409

    users[email] = {'password': password}
    save_users(users)

    return jsonify({'message': 'Signup successful! Please login.'}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email = data.get('email', '').strip().lower()
    password = data.get('password', '').strip()

    if not email or not password:
        return jsonify({'message': 'Email and password required'}), 400

    users = load_users()
    user = users.get(email)

    if not user or user.get('password') != password:
        return jsonify({'message': 'Invalid email or password'}), 401

    return jsonify({'message': 'Login successful!'}), 200

if __name__ == '__main__':
    app.run(debug=False, port=5000)