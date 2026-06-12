from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME")
APP_VERSION = os.getenv("APP_VERSION")

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )


@app.route("/")
def home():

    try:
        conn = get_connection()
        conn.close()
        estado = "Conectado"

    except Exception:
        estado = "Desconectado"

    return jsonify({
        "aplicacion": APP_NAME,
        "version": APP_VERSION,
        "postgresql": estado
    })


@app.route("/productos")
def productos():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, nombre, precio, stock
        FROM productos
        ORDER BY id
    """)

    datos = cursor.fetchall()

    productos = []

    for item in datos:
        productos.append({
            "id": item[0],
            "nombre": item[1],
            "precio": float(item[2]),
            "stock": item[3]
        })

    cursor.close()
    conn.close()

    return jsonify(productos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)