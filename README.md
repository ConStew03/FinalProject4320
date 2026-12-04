# Trip Reservation System — IT 4320 Final Project (Team 11)

A Flask web app, run in Docker, where students reserve seats on the bus to the
hackathon and an administrator sees the seating chart, total sales and all
reservations. The bus has 48 seats (12 rows of 4) and each seat's price comes
from `get_cost_matrix()`.

## Run it

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/) running.

```bash
git clone https://github.com/ConStew03/FinalProject4320.git
cd FinalProject4320
docker compose up --build
```

Open **http://localhost:5005**. Stop it with `Ctrl+C`, then `docker compose down`.

The project folder is mounted into the container, so code changes reload
automatically and reservations are saved to `data/reservations.db`.

### Without Docker (optional)

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # http://localhost:5000
```

## Project layout

```
app.py                Flask app, SQLAlchemy setup, routes
templates/base.html   Shared layout with the "Main Menu" link on every page
templates/*.html      One template per page
static/style.css      Shared styles
data/reservations.db  SQLite database from the course (reservations + admins)
data/schema.sql       Table definitions
Dockerfile            Container image
docker-compose.yml    Runs the app on port 5005
```

New pages should `{% extends "base.html" %}` so they get the main menu link.

## Database

`data/reservations.db` has two tables (see `data/schema.sql`):

- **reservations**: `id`, `passengerName`, `seatRow`, `seatColumn`, `eTicketNumber`, `created`.
  Seats are stored 0-indexed (rows 0–11, columns 0–3).
- **admins**: `username`, `password`.

Use SQLAlchemy for all database work: import `db` from `app.py`.

## Who's doing what (Jira project FNL)

| Story | Work | Owner |
|---|---|---|
| FNL-1 | Repo, Flask app in Docker, main menu, base template | Connor |
| FNL-2 | SQLAlchemy models, cost matrix, seating chart | Owen |
| FNL-3 | Reserve a seat page and reservation code | Joey |
| FNL-4 | Admin login page | Clyde |
| FNL-5 | Admin page: seating chart and total sales | Owen |
| FNL-6 | Admin page: reservation list with delete buttons | Clyde |
| FNL-7 | Use case diagram and descriptions | Joey |
| FNL-8 | Test everything and submit the final PDF | Connor |

## Working on a story

1. `git pull` to get the latest `main`.
2. Make a branch named after your story: `git checkout -b FNL-3-reserve-page`.
3. Commit your work, push the branch, and open a pull request into `main`.
4. Move your Jira card to **Done** once it is merged.
