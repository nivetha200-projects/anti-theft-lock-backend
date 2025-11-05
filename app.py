from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# --- MySQL connection ---
db = mysql.connector.connect(
    host="localhost",
    user="root",  # your MySQL username
    password="jo@yc$e1707",  # replace this with your MySQL root password
    database="joyce_proj"  # your database name
)

cursor = db.cursor(dictionary=True)

# --- Test route ---
@app.route('/test', methods=['GET'])
def test():
    return jsonify({"message": "Flask API connected successfully!"})

# --- Register device ---
@app.route('/register', methods=['POST'])
def register_device():
    data = request.json
    device_id = data.get('device_id')
    owner_name = data.get('owner_name')

    query = "INSERT INTO devices (device_id, owner_name) VALUES (%s, %s)"
    cursor.execute(query, (device_id, owner_name))
    db.commit()

    return jsonify({"message": "Device registered successfully!"})

# --- Get all devices ---
@app.route('/devices', methods=['GET'])
def get_devices():
    cursor.execute("SELECT * FROM devices")
    result = cursor.fetchall()
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
