import os
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Use SQLite DB in a local data directory (persistent via volume mount)
os.makedirs("data", exist_ok=True)
db_path = os.path.join("data", "app.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    course = db.Column(db.String(120), nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email, "course": self.course}

@app.before_first_request
def create_tables():
    db.create_all()

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/students", methods=["GET"])
def list_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students]), 200

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(force=True, silent=True) or {}
    if not all(k in data for k in ("name", "email", "course")):
        return jsonify({"error": "name, email, course required"}), 400

    s = Student(name=data["name"], email=data["email"], course=data["course"])
    db.session.add(s)
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 400

    return jsonify(s.to_dict()), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
