import json
import random
from flask import Flask, flash, jsonify, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import (
    get_db_connection,
    login_required,
    selection_sort_mazes,
    validate_maze_input,
)

app = Flask(__name__)

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


def generate_maze_grid(size):
    dim = size if size % 2 == 1 else size + 1
    grid = [[1 for _ in range(dim)] for _ in range(dim)]

    def carve(r, c):
        grid[r][c] = 0
        directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
        random.shuffle(directions)
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < dim - 1 and 1 <= nc < dim - 1 and grid[nr][nc] == 1:
                grid[r + dr // 2][c + dc // 2] = 0
                carve(nr, nc)

    carve(1, 1)
    grid[1][1] = 2
    grid[dim - 2][dim - 2] = 3
    return grid


@app.route("/")
@login_required
def index():
    sort_order = request.args.get("sort", "asc")
    reverse_flag = sort_order == "desc"

    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT mazes.id, mazes.title, mazes.size, mazes.created_at,
               solutions.steps_count, solutions.solve_time_ms
        FROM mazes
        LEFT JOIN solutions ON mazes.id = solutions.maze_id
        WHERE mazes.user_id = ?
        """,
        (session["user_id"],),
    ).fetchall()
    conn.close()

    sorted_mazes = selection_sort_mazes(rows, key_name="steps_count", reverse=reverse_flag)
    return render_template("index.html", mazes=sorted_mazes, sort_order=sort_order)


@app.route("/register", methods=["GET", "POST"])
def register():
    session.clear()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirmation = request.form.get("confirmation", "")

        if not username:
            flash("Username is required.", "danger")
            return render_template("register.html")
        if not password:
            flash("Password is required.", "danger")
            return render_template("register.html")
        if password != confirmation:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        hashed_pw = generate_password_hash(password)
        conn = get_db_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                (username, hashed_pw),
            )
            conn.commit()
            session["user_id"] = cursor.lastrowid
            session["username"] = username
        except Exception:
            conn.close()
            flash("Username already exists.", "danger")
            return render_template("register.html")

        conn.close()
        flash("Registered successfully!", "success")
        return redirect("/")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    session.clear()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Must provide username and password.", "danger")
            return render_template("login.html")

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()

        if user is None or not check_password_hash(user["hash"], password):
            flash("Invalid username and/or password.", "danger")
            return render_template("login.html")

        session["user_id"] = user["id"]
        session["username"] = user["username"]
        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/create", methods=["GET", "POST"])
@login_required
def create_maze():
    if request.method == "POST":
        title = request.form.get("title", "")
        size = request.form.get("size", "")

        is_valid, error_msg = validate_maze_input(title, size)
        if not is_valid:
            flash(error_msg, "danger")
            return render_template("create.html")

        size_int = int(size)
        grid = generate_maze_grid(size_int)
        grid_json = json.dumps(grid)

        conn = get_db_connection()
        cursor = conn.execute(
            "INSERT INTO mazes (user_id, title, size, grid_data) VALUES (?, ?, ?, ?)",
            (session["user_id"], title.strip(), size_int, grid_json),
        )
        new_maze_id = cursor.lastrowid
        conn.commit()
        conn.close()

        flash("Maze generated! Click 'Solve with BFS' to animate.", "success")
        return redirect(f"/maze/{new_maze_id}")

    return render_template("create.html")


@app.route("/maze/<int:maze_id>")
@login_required
def view_maze(maze_id):
    conn = get_db_connection()
    maze = conn.execute(
        "SELECT * FROM mazes WHERE id = ? AND user_id = ?",
        (maze_id, session["user_id"]),
    ).fetchone()
    solution = conn.execute(
        "SELECT * FROM solutions WHERE maze_id = ? ORDER BY id DESC LIMIT 1",
        (maze_id,),
    ).fetchone()
    conn.close()

    if maze is None:
        flash("Maze not found.", "danger")
        return redirect("/")

    return render_template("maze.html", maze=maze, solution=solution)


@app.route("/save_solution/<int:maze_id>", methods=["POST"])
@login_required
def save_solution(maze_id):
    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "message": "Invalid JSON"}), 400

    steps = int(data.get("steps_count", 0))
    visited = int(data.get("visited_nodes", 0))
    time_ms = int(data.get("solve_time_ms", 0))

    conn = get_db_connection()
    maze = conn.execute(
        "SELECT id FROM mazes WHERE id = ? AND user_id = ?",
        (maze_id, session["user_id"]),
    ).fetchone()

    if maze:
        conn.execute(
            "INSERT INTO solutions (maze_id, steps_count, visited_nodes, solve_time_ms) VALUES (?, ?, ?, ?)",
            (maze_id, steps, visited, time_ms),
        )
        conn.commit()
    conn.close()

    return jsonify({"status": "saved"})


@app.route("/edit/<int:maze_id>", methods=["POST"])
@login_required
def edit_maze(maze_id):
    new_title = request.form.get("title", "").strip()
    if not new_title or len(new_title) > 50:
        flash("Title must be between 1 and 50 characters.", "danger")
        return redirect("/")

    conn = get_db_connection()
    conn.execute(
        "UPDATE mazes SET title = ? WHERE id = ? AND user_id = ?",
        (new_title, maze_id, session["user_id"]),
    )
    conn.commit()
    conn.close()

    flash("Maze title updated.", "success")
    return redirect("/")


@app.route("/delete/<int:maze_id>", methods=["POST"])
@login_required
def delete_maze(maze_id):
    conn = get_db_connection()
    conn.execute(
        "DELETE FROM mazes WHERE id = ? AND user_id = ?",
        (maze_id, session["user_id"]),
    )
    conn.commit()
    conn.close()

    flash("Maze deleted.", "info")
    return redirect("/")


@app.route("/stats")
@login_required
def stats():
    conn = get_db_connection()
    summary = conn.execute(
        """
        SELECT mazes.size,
               COUNT(DISTINCT mazes.id) AS total_mazes,
               COUNT(solutions.id) AS total_solves,
               ROUND(AVG(solutions.steps_count), 1) AS avg_steps,
               ROUND(AVG(solutions.solve_time_ms), 1) AS avg_time
        FROM mazes
        LEFT JOIN solutions ON mazes.id = solutions.maze_id
        WHERE mazes.user_id = ?
        GROUP BY mazes.size
        ORDER BY mazes.size ASC
        """,
        (session["user_id"],),
    ).fetchall()
    conn.close()

    return render_template("stats.html", summary=summary)


if __name__ == "__main__":
    app.run(debug=True)