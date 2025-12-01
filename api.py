from flask import Flask, request, jsonify
from flask_cors import CORS
import parkinsons_tuning as pt  # import your file

app = Flask(__name__)
CORS(app)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = data.get("features", [])

    # Simple example: call a function inside parkinsons_tuning.py
    result = pt.predict(features)   # create this function in your file
    return jsonify({"prediction": result})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "running"})

if __name__ == '__main__':
    app.run(port=5000)
