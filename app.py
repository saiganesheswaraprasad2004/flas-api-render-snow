from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    score = data.get('score', 0)
    age = data.get('age', 0)
    category = "VIP" if age >= 50 else "regular"
    if score > 90:
        status = "most efficient"
    elif score >= 60:
        status = "approved"
    else:
        status = "not approved"
    notes = f"User is {category}. {'Excellent' if status=='most efficient' else 'Needs review'}"
    return jsonify({
        'status': status,
        'efficiency_score': score,
        'category': category,
        'notes': notes
    })

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
