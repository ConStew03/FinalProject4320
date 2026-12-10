from flask import flash, redirect, url_for
from login import admin_required
from models import db, Reservation


def register_admin_routes(app):
    """Add the delete reservation route to the app (FNL-6)."""

    @app.route("/admin/delete/<int:reservation_id>", methods=["POST"])
    @admin_required
    def delete_reservation(reservation_id):
        reservation = db.session.get(Reservation, reservation_id)

        if reservation is None:
            flash("That reservation has already been deleted.", "error")
        else:
            db.session.delete(reservation)
            db.session.commit()
            flash("Reservation deleted successfully.", "success")

        return redirect(url_for("admin"))
