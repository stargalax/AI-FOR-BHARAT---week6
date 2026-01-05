from flask import Flask, request, jsonify
from decision_engine import AWSDecisionEngine, WorkloadRequirements
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow frontend from file://

@app.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    req = WorkloadRequirements(**data)
    engine = AWSDecisionEngine()
    result = engine.recommend_service(req)
    return jsonify(result)

@app.route("/", methods=["GET"])
def home():
    return "Cloud Referee Backend is running"

if __name__ == "__main__":
    app.run(debug=True)
