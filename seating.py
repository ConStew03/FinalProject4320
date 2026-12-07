from models import Reservation


def get_cost_matrix():
    return [[100, 75, 50, 100] for row in range(12)]


def get_seating_chart():
    cost_matrix = get_cost_matrix()
    reservations = Reservation.query.all()

    reserved_seats = {
        (reservation.seatRow, reservation.seatColumn)
        for reservation in reservations
    }

    seating_chart = []

    for row in range(12):
        seats = []

        for column in range(4):
            seats.append({
                "row": row,
                "column": column,
                "price": cost_matrix[row][column],
                "reserved": (row, column) in reserved_seats
            })

        seating_chart.append(seats)

    return seating_chart