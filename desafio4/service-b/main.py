from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)
SERVICE_A_URL = os.environ.get("SERVICE_A_URL", "http://service-a:3001/users")

@app.route("/info")
def info():
    try:
        r = requests.get(SERVICE_A_URL, timeout=3)
        users = r.json()
    except Exception as e:
        return jsonify({"error": "failed to reach service-a", "detail": str(e)}), 500

    result = []
    for u in users:
        result.append({
            "id": u["id"],
            "summary": f'Usuário {u["name"]} — ativo desde {u.get("since", "N/A")}'
        })
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3002)
