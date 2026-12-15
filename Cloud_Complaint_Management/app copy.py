from datetime import datetime
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from pathlib import Path

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///complaints.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(30), nullable=False, default="Pending")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


@app.context_processor
def inject_year():
    return {"current_year": datetime.now().year}


@app.route("/")
def home():
    total = Complaint.query.count()
    resolved = Complaint.query.filter_by(status="Resolved").count()
    pending = Complaint.query.filter_by(status="Pending").count()
    recent = Complaint.query.order_by(Complaint.created_at.desc()).limit(3).all()
    return render_template("index.html", total=total, resolved=resolved, pending=pending, recent=recent)


@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        if not all([name, title, category, description]):
            flash("Please complete every field before submitting.", "error")
            return render_template("submit_complaint.html")
        if len(name) > 100 or len(title) > 150:
            flash("Please shorten your name or complaint title.", "error")
            return render_template("submit_complaint.html")

        complaint = Complaint(name=name, title=title, category=category, description=description)
        db.session.add(complaint)
        db.session.commit()
        flash(f"Your complaint was submitted. Your reference number is #{complaint.id}.", "success")
        return redirect(url_for("dashboard"))

    return render_template("submit_complaint.html")


@app.route("/dashboard")
def dashboard():
    complaints = Complaint.query.order_by(Complaint.created_at.desc()).all()
    return render_template("dashboard.html", complaints=complaints)


@app.route("/admin")
def admin():
    complaints = Complaint.query.order_by(Complaint.created_at.desc()).all()
    total = Complaint.query.count()
    pending = Complaint.query.filter_by(status="Pending").count()
    progress = Complaint.query.filter_by(status="In Progress").count()
    resolved = Complaint.query.filter_by(status="Resolved").count()
    return render_template(
        "admin_dashboard.html", complaints=complaints, total=total,
        pending=pending, progress=progress, resolved=resolved
    )


@app.route("/admin/update/<int:complaint_id>", methods=["POST"])
def update_status(complaint_id):
    complaint = db.get_or_404(Complaint, complaint_id)
    new_status = request.form.get("status", "")
    if new_status not in {"Pending", "In Progress", "Resolved"}:
        flash("That status is not valid.", "error")
    else:
        complaint.status = new_status
        db.session.commit()
        flash(f"Complaint #{complaint.id} was updated to {new_status}.", "success")
    return redirect(url_for("admin"))


@app.route("/health")
def health():
    return {"status": "healthy"}


with app.app_context():
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.create_all()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
