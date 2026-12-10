
from flask import Blueprint, render_template, redirect, url_for, session, flash
from models import db, Reservation
from seating import get_seating_chart, calculate_total_sales

admin_bp = Blueprint("admin_bp", __name__)

@admin_bp.route("/admin")
def admin():
    if not session.get("admin_logged_in"):
        flash("Please log in as an admin to view this page.", "error")
        return redirect(url_for("admin_login"))

    reservations = Reservation.query.all()
    seating_chart = get_seating_chart(reservations)
    total_sales = calculate_total_sales(reservations)

    return render_template(
        "reservationlist.html",
        reservations=reservations,
        seating_chart=seating_chart,
        total_sales=total_sales,
    )

@admin_bp.route("/admin/delete/<int:reservation_id>", methods=["POST"])
def delete_reservation(reservation_id):
    if not session.get("admin_logged_in"):
        flash("Unauthorized action. Please log in.", "error")
        return redirect(url_for("admin_login"))

    reservation = Reservation.query.get_or_404(reservation_id)
    db.session.delete(reservation)
    db.session.commit()

    flash("Reservation deleted successfully.", "success")
    return redirect(url_for("admin_bp.admin"))  