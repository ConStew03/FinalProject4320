from functools import wraps
from flask import render_template, request, redirect, url_for, session, flash
from models import Admin


def admin_required(f):
    """Send anyone who isn't logged in as an admin to the login page."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "admin_user" not in session:
            flash("Please log in as an administrator first.", "error")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated_function


def register_login_routes(app):
    """Add the admin login and logout pages to the app (FNL-4)."""

    @app.route("/admin/login", methods=["GET", "POST"])
    def admin_login():
        if "admin_user" in session:
            return redirect(url_for("admin"))

        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "").strip()

            if not username or not password:
                flash("Username and password are required.", "error")
                return render_template("admin_login.html")

            admin = Admin.query.filter_by(username=username, password=password).first()
            if admin:
                session["admin_user"] = admin.username
                flash(f"Logged in as {admin.username}.", "success")
                return redirect(url_for("admin"))

            flash("Invalid username or password.", "error")

        return render_template("admin_login.html")

    @app.route("/admin/logout")
    def admin_logout():
        session.pop("admin_user", None)
        flash("Logged out.", "success")
        return redirect(url_for("main_menu"))
