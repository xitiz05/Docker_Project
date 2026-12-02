import psycopg2
from flask import Flask

app = Flask(__name__)

DB_CONFIG = {
    "host": "pg_container",
    "port": 5432,
    "user": "postgres",
    "password": "demopassword",
    "dbname": "demodb",
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

@app.route("/")
def home():
    return "Hello, Flask!"

@app.route("/insert_data")
def insert_data():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO users (city, temperature) VALUES (%s, %s)",
        ("Kathmandu", 22.5),
    )
    connection.commit()
    cursor.close()
    connection.close()
    return "Data inserted!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)