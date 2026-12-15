from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-later"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///complaints.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        complaint = Complaint(
            name=request.form["name"],
            title=request.form["title"],
            category=request.form["category"],
            description=request.form["description"]
        )
        db.session.add(complaint)
        db.session.commit()
        return redirect(url_for("dashboard"))

    return render_template("submit_complaint.html")

@app.route("/dashboard")
def dashboard():
    complaints = Complaint.query.order_by(Complaint.created_at.desc()).all()
    return render_template("dashboard.html", complaints=complaints)

@app.route("/health")
def health():
    return {"status": "healthy"}

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
