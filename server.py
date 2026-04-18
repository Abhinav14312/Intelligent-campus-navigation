from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from agents import NavigationAgent as NavLogic
app = Flask(__name__)
CORS(app)
with open("campus.json") as f:
    campus = json.load(f)
@app.route("/route", methods=["POST"])
def get_route():
    data = request.json
    start = data["start"]
    end = data["end"]

    nav = NavLogic(campus)
    cost, path = nav.find_route(start, end)
    if cost == float("inf"):
        return jsonify({"error": "No path found"})
    return jsonify({
        "path": path,
        "time": cost
    })
if __name__ == "__main__":
    app.run(debug=True)