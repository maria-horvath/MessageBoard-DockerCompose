from flask import Flask, render_template, jsonify, request
import psycopg2
import os, time

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )

def wait_for_db(retries=5, delay=3):
    for attempt in range(retries):
        try:
            conn = get_db()
            conn.close()
            print("Database is ready!")
            return
        except psycopg2.OperationalError:
            print(f"Database not ready, retrying in {delay}s... ({attempt + 1}/{retries})")
            time.sleep(delay)
    raise Exception("Could not connect to database after several retries.")

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id SERIAL PRIMARY KEY,
            text TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/write", methods=["POST"])
def write():
    data = request.get_json()
    text = data.get("text")
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO messages (text) VALUES (%s);", (text,))
    conn.commit()
    conn.close()
    return jsonify({"status": "saved", "text": text})

@app.route("/read", methods=["GET"])
def read():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, text, created_at FROM messages ORDER BY id;")
    rows = cur.fetchall()
    conn.close()
    return jsonify([
        {"id": row[0], "text": row[1], "created_at": str(row[2])}
        for row in rows
    ])

if __name__ == "__main__":
    wait_for_db()
    init_db()
    app.run(host="0.0.0.0", port=5000)