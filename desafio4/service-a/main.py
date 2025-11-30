from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/users")
def users():
    data = [
        {"id": 1, "name": "Lucas", "since": "2020-01-10"},
        {"id": 2, "name": "Maria", "since": "2021-06-23"}
    ]
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001)
