from flask import Flask, jsonify, request
from places import places

app = Flask(__name__, static_folder="../frontend", static_url_path="")

REWARD = 10
FARES = {"City market": 300, "Railway station": 600, "Mall": 400}  # sample fares
FARES.update({p["name"]: 40 for p in places})  # sample fare inside campus
reports, cabs, wallet = [], [], {}


def body():
    return request.get_json(silent=True) or {}


def name_of(data):
    return str(data.get("user") or "").strip().lower()


def fail(message, code=400):
    return jsonify({"error": message}), code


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
    data = body()
    if not data.get("place") or not data.get("issue"):
        return fail("place and issue are required")
    for r in reports:
        if (r["place"], r["issue"]) == (data["place"], data["issue"]):
            return fail("already reported: confirm it instead", 409)
    reports.append({"id": len(reports) + 1, "place": data["place"],
                    "issue": data["issue"], "note": data.get("note", ""),
                    "user": name_of(data), "status": "Unverified"})
    return jsonify({"message": "saved"}), 201


@app.route("/api/reports/<int:report_id>/confirm", methods=["POST"])
def confirm(report_id):
    user = name_of(body())
    report = next((r for r in reports if r["id"] == report_id), None)
    if not report:
        return fail("report not found", 404)
    if not user or user == report["user"]:
        return fail("another student must confirm")
    if report["status"] == "Verified":
        return fail("already verified", 409)
    report["status"] = "Verified"
    if report["user"]:
        wallet[report["user"]] = wallet.get(report["user"], 0) + REWARD
    return jsonify({"message": "verified"})


@app.route("/api/wallet/<user>")
def get_wallet(user):
    return jsonify({"credits": wallet.get(user.strip().lower(), 0)})


def add_rider(cab, user):
    # at most 50 credits, and never more than the share of a full cab
    used = min(wallet.get(user, 0), 50, cab["fare"] // 4)
    wallet[user] = wallet.get(user, 0) - used
    cab["riders"][user] = used


@app.route("/api/cabs")
def list_cabs():
    result = []
    for c in cabs:
        share = round(c["fare"] / len(c["riders"]))
        result.append({**c, "share": share})
    return jsonify({"fares": FARES, "cabs": result})


@app.route("/api/cabs", methods=["POST"])
def book_cab():
    data = body()
    user = name_of(data)
    pickup = data.get("pickup") or "Main gate"
    drop = data.get("destination")
    if not user or drop not in FARES or not data.get("time"):
        return fail("name, destination and time are required")
    if pickup not in [p["name"] for p in places] or pickup == drop:
        return fail("choose a different campus pickup place")
    cab = {"id": len(cabs) + 1, "pickup": pickup, "destination": drop,
           "time": data["time"], "fare": FARES[drop], "riders": {}}
    add_rider(cab, user)
    cabs.append(cab)
    return jsonify({"message": "ride requested"}), 201


@app.route("/api/cabs/<int:cab_id>/join", methods=["POST"])
def join_cab(cab_id):
    user = name_of(body())
    cab = next((c for c in cabs if c["id"] == cab_id), None)
    if not cab or not user:
        return fail("ride and name are required")
    if user in cab["riders"] or len(cab["riders"]) >= 4:
        return fail("already joined or ride is full", 409)
    add_rider(cab, user)
    return jsonify({"message": "joined"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)