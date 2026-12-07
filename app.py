"""Trip Reservation System - IT 4320 Final Project (Team 11).

Students reserve a seat on the hackathon bus; an administrator logs in to see
the seating chart, total sales and every reservation.
"""
import os

from flask import Flask, render_template
from models import db
from seating import get_seating_chart

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "data", "reservations.db")

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# Needed for the admin login session (FNL-4). Set SECRET_KEY in .env for anything real.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")

# Shared SQLAlchemy handle. Models for the reservations and admins tables go in
# models.py (FNL-2) and import `db` from here.
db.init_app(app)
app.add_template_global(get_seating_chart)


@app.route("/")
def main_menu():
    """Main menu: reserve a seat or log in as an administrator (requirement B)."""
    return render_template("index.html")


@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    """Reserve a seat form and reservation code (FNL-3)."""
    return render_template("reserve.html")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    """Admin login form (FNL-4)."""
    return render_template("admin_login.html")


@app.route("/admin")
def admin():
    """Admin page: seating chart, total sales, reservation list (FNL-5, FNL-6)."""
    return render_template("admin.html")


if __name__ == "__main__":
    # 0.0.0.0 so the app is reachable from outside the Docker container
    app.run(host="0.0.0.0", port=5000, debug=os.environ.get("FLASK_DEBUG") == "1")
