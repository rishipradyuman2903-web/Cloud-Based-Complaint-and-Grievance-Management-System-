from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SECRET_KEY"] = "civicdesk-development-key-change-before-deployment"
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
    total = Complaint.query.count()
    pending = Complaint.query.filter_by(status="Pending").count()
    resolved = Complaint.query.filter_by(status="Resolved").count()
    recent = Complaint.query.order_by(
        Complaint.created_at.desc()
    ).limit(3).all()

    return render_template(
        "index.html",
        total=total,
        pending=pending,
        resolved=resolved,
        recent=recent
    )


@app.route("/submit", methods=["GET", "POST"])
def submit():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        if not all([name, title, category, description]):
            flash("Please complete all required fields.", "error")
            return render_template("submit_complaint.html")

        complaint = Complaint(
            name=name,
            title=title,
            category=category,
            description=description,
            status="Pending"
        )

        db.session.add(complaint)
        db.session.commit()

        flash("Your complaint has been submitted successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("submit_complaint.html")


@app.route("/dashboard")
def dashboard():
    complaints = Complaint.query.order_by(
        Complaint.created_at.desc()
    ).all()

    return render_template(
        "dashboard.html",
        complaints=complaints
    )


@app.route("/admin")
def admin():
    complaints = Complaint.query.order_by(
        Complaint.created_at.desc()
    ).all()

    total = Complaint.query.count()
    pending = Complaint.query.filter_by(status="Pending").count()
    progress = Complaint.query.filter_by(status="In Progress").count()
    resolved = Complaint.query.filter_by(status="Resolved").count()

    return render_template(
        "admin_dashboard.html",
        complaints=complaints,
        total=total,
        pending=pending,
        progress=progress,
        resolved=resolved
    )


@app.route("/admin/update/<int:complaint_id>", methods=["POST"])
def update_status(complaint_id):
    complaint = db.session.get(Complaint, complaint_id)

    if complaint is None:
        return "Complaint not found", 404

    new_status = request.form.get("status", "")

    if new_status not in ["Pending", "In Progress", "Resolved"]:
        flash("Invalid complaint status.", "error")
        return redirect(url_for("admin"))

    complaint.status = new_status
    db.session.commit()

    flash("Complaint status updated successfully!", "success")
    return redirect(url_for("admin"))


@app.route("/health")
def health():
    return {"status": "healthy"}


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
