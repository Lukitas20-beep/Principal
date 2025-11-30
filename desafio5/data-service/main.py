from flask import Flask, request, jsonify
import jwt
import requests

AUTH_URL = "http://auth-service:3001/public_key"

app = Flask(__name__)

@app.route("/data")
def protected_data():
    token = request.headers.get("Authorization")

    if not token:
        return jsonify({"error": "Token não enviado"}), 401

    token = token.replace("Bearer ", "")

    try:
        public_key = requests.get(AUTH_URL).json()["public_key"]
        decoded = jwt.decode(token, public_key, algorithms=["HS256"])
    except Exception as e:
        return jsonify({"error": "Token inválido", "details": str(e)}), 401

    return jsonify({
        "message": "Acesso autorizado",
        "user": decoded["sub"]
    })


@app.route("/")
def home():
    return {"service": "data-service", "status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3002)
