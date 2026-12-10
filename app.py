"""Trip Reservation System - IT 4320 Final Project (Team 11).

Students reserve a seat on the hackathon bus; an administrator logs in to see
the seating chart, total sales and every reservation.
"""
import os

from flask import Flask, render_template, request
from models import db, Reservation
from seating import get_seating_chart, get_cost_matrix
from login import admin_required, register_login_routes
from admin_route import register_admin_routes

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

def generate_reservation_code(first_name):
    """Generate a reservation code by interleaving INFOTC4320."""

    code_letters = "INFOTC4320"
    result = ""

    for i in range(len(first_name)):
        result += first_name[i]

        if i < len(code_letters):
            result += code_letters[i]

    if len(first_name) < len(code_letters):
        result += code_letters[len(first_name):]

    return result

@app.route("/")
def main_menu():
    """Main menu: reserve a seat or log in as an administrator (requirement B)."""
    return render_template("index.html")


@app.route("/reserve", methods=["GET", "POST"])
def reserve():
    """Reserve a seat form and reservation code (FNL-3)."""
    message = None
    error = None
    reservation_code = None

    if request.method == "POST":

        # Get information from the reservation form
        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()

        try:
            seat_row = int(request.form.get("seat_row", ""))
            seat_column = int(request.form.get("seat_column", ""))

        except ValueError:
            error = "Please enter valid numbers for the seat row and column."

        if not error:

            # Validate passenger names
            if not first_name or not last_name:
                error = "Please enter both your first and last name."

            # Validate row
            elif seat_row < 1 or seat_row > 12:
                error = "Seat row must be between 1 and 12."

            # Validate column
            elif seat_column < 1 or seat_column > 4:
                error = "Seat column must be between 1 and 4."

            else:

                # Convert displayed seat numbers to database numbers
                database_row = seat_row - 1
                database_column = seat_column - 1

                # Check whether the seat is already reserved
                existing_reservation = Reservation.query.filter_by(
                    seatRow=database_row,
                    seatColumn=database_column
                ).first()

                if existing_reservation:
                    error = "That seat is already reserved. Please choose another seat."

                else:

                    # Generate the reservation code
                    reservation_code = generate_reservation_code(first_name)

                    # Combine first and last name
                    passenger_name = first_name + " " + last_name

                    # Create the reservation
                    new_reservation = Reservation(
                        passengerName=passenger_name,
                        seatRow=database_row,
                        seatColumn=database_column,
                        eTicketNumber=reservation_code
                    )

                    # Save reservation using SQLAlchemy
                    try:
                        db.session.add(new_reservation)
                        db.session.commit()

                        message = "Your reservation was successfully completed!"

                    except Exception:
                        db.session.rollback()
                        error = "Unable to save your reservation. Please try again."
                        reservation_code = None

    return render_template(
        "reserve.html",
        message=message,
        error=error,
        reservation_code=reservation_code
    )


# Admin login and logout pages live in login.py (FNL-4)
register_login_routes(app)

# Deleting reservations lives in admin_route.py (FNL-6)
register_admin_routes(app)


@app.route("/admin")
@admin_required
def admin():
    """Admin page: seating chart, total sales, reservation list (FNL-5, FNL-6)."""

    # Get all reservations from the database
    reservations = Reservation.query.all()

    # Get the pricing matrix
    cost_matrix = get_cost_matrix()

    # Calculate total sales from reserved seats
    total_sales = 0

    for reservation in reservations:
        total_sales += cost_matrix[reservation.seatRow][reservation.seatColumn]

    # Display the seating chart and total sales
    return render_template(
        "admin.html",
        seating_chart=get_seating_chart(),
        total_sales=total_sales,
        reservations=reservations
    )


if __name__ == "__main__":
    # 0.0.0.0 so the app is reachable from outside the Docker container
    app.run(host="0.0.0.0", port=5000, debug=os.environ.get("FLASK_DEBUG") == "1")