from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
DATA_FILE = 'todos.json'
PASSWORD = 'moussmouss'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f)

def check_auth():
    auth_header = request.headers.get('Authorization')
    if auth_header == PASSWORD:
        return True
    return False

@app.route('/todos', methods=['GET'])
def get_todos():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify(load_data())

@app.route('/todos', methods=['POST'])
def update_todos():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    data = request.json
    save_data(data)
    return jsonify({'status': 'success'})

@app.route('/health', methods=['GET'])
def health_check():
    if not check_auth():
        return jsonify({'error': 'Unauthorized'}), 401
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
