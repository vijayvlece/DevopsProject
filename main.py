
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# In-memory store (replace with DB in production)
submissions = []

@app.route("/")
def index():
    return render_template("form.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.form
    entry = {
        "name":  data.get("name"),
        "email": data.get("email"),
        "message": data.get("message"),
    }
    submissions.append(entry)
    return jsonify({"status": "success", "data": entry}), 201

@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/submissions")
def list_submissions():
    return jsonify(submissions), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

