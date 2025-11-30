from flask import Flask, jsonify, request
import jwt
import datetime

app = Flask(__name__)

PRIVATE_KEY = "secret123"  # Em produção, use variáveis de ambiente

@app.route("/token", methods=["POST"])
def generate_token():
    data = request.json
    username = data.get("username", "guest")

    payload = {
        "sub": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    }

    token = jwt.encode(payload, PRIVATE_KEY, algorithm="HS256")
    return jsonify({"token": token})


@app.route("/public_key")
def public_key():
    return jsonify({"public_key": PRIVATE_KEY})


@app.route("/")
def home():
    return {"service": "auth-service", "status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001)
