# Trip Reservation System — IT 4320 Final Project (Team 11)

A Flask web app, run in Docker, where students reserve seats on the bus to the
hackathon and an administrator sees the seating chart, total sales and every
reservation. The bus has 48 seats (12 rows of 4).

**Jira board:** project **FNL** (Team11Final) · **Due:** Fri Dec 11, 11:59pm

---

## Who's doing what

| Person | Sprint 1 (now – Dec 7) | Sprint 2 (Dec 8 – Dec 11) |
|---|---|---|
| **Connor** | FNL-1: Repo, Flask app in Docker, main menu ✅ | FNL-8: Test everything and submit the final PDF |
| **Owen** | FNL-2: SQLAlchemy models, cost matrix, seating chart | FNL-5: Admin page seating chart and total sales |
| **Joey** | FNL-3: Reserve a seat page and reservation code | FNL-7: Use case diagram and descriptions |
| **Clyde** | FNL-4: Admin login page | FNL-6: Admin page reservation list with delete buttons |

Open your story in Jira for the full checklist (acceptance criteria).

---

## First-time setup (about 15 minutes)

### 1. Install these (skip any you already have)

| Tool | What it's for | Download |
|---|---|---|
| **Git** | Getting the code and sharing your changes | https://git-scm.com/downloads |
| **Docker Desktop** | Running the app — no Python setup needed | https://www.docker.com/products/docker-desktop/ |
| **VS Code** (or any editor) | Editing the code | https://code.visualstudio.com/ |

After installing Docker Desktop, **open it once** and wait until it says Docker is
running (whale icon in the menu bar / system tray). On Windows it may ask you to
install WSL — say yes and restart.

### 2. Accept the GitHub invite

Connor added you as a collaborator. Check your email (or
https://github.com/notifications) and accept the invite to
**ConStew03/FinalProject4320**. You can't push code until you accept it.

### 3. Download the project

Open **Terminal** (Mac) or **Git Bash** (Windows) and run:

```bash
git clone https://github.com/ConStew03/FinalProject4320.git
cd FinalProject4320
```

### 4. Start the app

With Docker Desktop running:

```bash
docker compose up --build
```

The first run takes a minute or two. When you see `Running on all addresses`,
open **http://localhost:5005** in your browser. You should see the Main Menu.
(Ignore the `:5000` addresses Docker prints — those are inside the container.
Always use **5005**.)

To stop the app: press **Ctrl+C** in the terminal, then run `docker compose down`.

**That's it — you're set up.** Next time you only need step 4.

---

## Day-to-day: working on your story

```bash
# 1. Get everyone's latest work
git checkout main
git pull

# 2. Make a branch for your story (use your story number)
git checkout -b FNL-3-reserve-page

# 3. Start the app and edit code — the page updates when you save and refresh
docker compose up --build

# 4. When something works, save it to Git
git add .
git commit -m "FNL-3: add reservation form"

# 5. Upload your branch
git push -u origin FNL-3-reserve-page
```

Then go to the repo on GitHub, click **Compare & pull request**, and create it.
Let the group chat know so someone can look at it and merge it. After it's merged,
move your Jira card to **Done**.

**Tips**
- Pull `main` often (`git checkout main && git pull`), especially before starting
  something new, so you're building on the latest code.
- Commit small and often. It's much easier to undo a small mistake.
- Stuck for more than 30 minutes? Ask in the group chat.

---

## Where things go

```
app.py                Flask app, database setup, and all routes (URLs)
templates/            One HTML page per screen
  base.html           Shared layout: header + "Main Menu" link on every page
  index.html          Main menu
  reserve.html        Reserve a seat page          (Joey, FNL-3)
  admin_login.html    Admin login page             (Clyde, FNL-4)
  admin.html          Admin portal                 (Owen FNL-5, Clyde FNL-6)
static/style.css      Shared styles
data/reservations.db  The SQLite database from the course
data/schema.sql       Table definitions
Dockerfile            How the app's container is built
docker-compose.yml    Runs the app on http://localhost:5005
requirements.txt      Python packages (Flask, Flask-SQLAlchemy)
```

**Every new page must start with `{% extends "base.html" %}`** — that's what gives
it the Main Menu link the assignment requires.

---

## The database

`data/reservations.db` comes from the course and has two tables:

**reservations**

| Column | Example | Notes |
|---|---|---|
| `id` | 1 | Auto number |
| `passengerName` | Alice | |
| `seatRow` | 0 | **0–11** (row 1 on screen = 0 in the database) |
| `seatColumn` | 2 | **0–3** |
| `eTicketNumber` | AIlNiFcOeTC4320 | The reservation code |
| `created` | 2024-04-21 20:45:32 | Filled in automatically |

**admins**: `username`, `password` (e.g. `admin1` / `12345`).

**Reservation code rule:** take the first name and `INFOTC4320` and alternate their
letters, then add whatever is left of `INFOTC4320`.
Alice → `AIlNiFcOeTC4320`, Bob → `BIoNbFOTC4320`.

**Seat prices** come from the provided `get_cost_matrix()`: every row costs
$100, $75, $50, $100 for seats 1–4. With just the starting data, total sales = **$700**.

The assignment requires **SQLAlchemy** for all database work — import `db` from
`app.py` rather than using `sqlite3` directly.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Cannot connect to the Docker daemon` / `docker: command not found` | Open Docker Desktop and wait until it says it's running, then try again. |
| `port is already allocated` | Something else is using port 5005. Run `docker compose down`, or change `"5005:5000"` in `docker-compose.yml` to `"5006:5000"` and use http://localhost:5006. |
| My change doesn't show up | Save the file and refresh the browser. Still nothing? Stop with Ctrl+C and run `docker compose up --build` again. |
| The page shows an error | Look at the terminal running Docker — the full error is printed there. |
| I messed up the test data | `git checkout data/reservations.db` puts the database back to the original. |
| `git push` is rejected / permission denied | Make sure you accepted the GitHub invite (step 2). |
| `git pull` says you have local changes | Commit them first (`git add .` then `git commit -m "..."`), then pull again. |

### Running without Docker (optional)

Only if Docker won't work on your computer. Needs Python 3.10+.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py                    # then open http://localhost:5000
```
