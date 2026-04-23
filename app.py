from flask import Flask, render_template, jsonify
import random
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Initialize DB
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            system TEXT,
            cpu INTEGER,
            memory INTEGER,
            disk INTEGER,
            health INTEGER,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

def generate_system(name):
    cpu = random.randint(10, 95)
    memory = random.randint(20, 90)
    disk = random.randint(30, 95)

    health = 100 - (cpu + memory + disk)//3

    alert = "OK"
    if cpu > 85 or memory > 80 or disk > 90:
        alert = "CRITICAL"
    elif cpu > 70 or memory > 65:
        alert = "WARNING"

    return {
        "name": name,
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "health": health,
        "alert": alert
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/systems')
def systems():
    systems = [
        generate_system("VM1"),
        generate_system("VM2"),
        generate_system("Container1"),
        generate_system("Container2")
    ]

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    for s in systems:
        c.execute('''
            INSERT INTO logs (system, cpu, memory, disk, health, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (s['name'], s['cpu'], s['memory'], s['disk'], s['health'], datetime.now()))

    conn.commit()
    conn.close()

    return jsonify(systems)

@app.route('/logs')
def logs():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('SELECT * FROM logs ORDER BY id DESC LIMIT 20')
    rows = c.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == '__main__':
    app.run(debug=True)