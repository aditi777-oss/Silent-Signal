from flask import Flask, jsonify, request
from places import places
app = Flask(__name__, static_folder="../frontend", static_url_path="")


reports = []

@app.route("/")
def home():
    return app.send_static_file("index.html")

@app.route("/api/places")
def get_places():
    return jsonify(places)

@app.route("/api/reports/<place>")
def get_reports(place):
    return jsonify([r for r in reports if r["place"] == place])

@app.route("/api/reports", methods=["POST"])
def add_report():
    data = request.get_json(silent=True) or {}
    if not data.get("place") or not data.get("issue"):
        return jsonify({"error": "place and issue are required"}), 400
    reports.append(data)
    return jsonify({"message": "saved"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)