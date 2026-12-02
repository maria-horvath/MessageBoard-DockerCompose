from flask import Flask, render_template
import psycopg2
import os, time

app= Flask(__name__)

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

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    wait_for_db()
    app.run(host="0.0.0.0", port=5000)