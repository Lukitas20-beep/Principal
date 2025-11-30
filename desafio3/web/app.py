from flask import Flask, jsonify
import psycopg2
import redis
import time

app = Flask(__name__)

@app.route("/")
def index():
    # testa postgres
    pg_ok = False
    try:
        conn = psycopg2.connect(host="db", user="postgres", password="postgres", database="demo")
        conn.close()
        pg_ok = True
    except:
        pass

    # testa redis
    redis_ok = False
    try:
        r = redis.Redis(host="cache", port=6379)
        r.set("ping", "pong")
        redis_ok = True
    except:
        pass

    return jsonify({"postgres": pg_ok, "redis": redis_ok})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
