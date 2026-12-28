import sqlite3
from functools import wraps
from flask import redirect, session


def get_db_connection():
    conn = sqlite3.connect("maze.db")
    conn.row_factory = sqlite3.Row
    return conn


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function


def validate_maze_input(title, size):
    if not title or len(title.strip()) == 0:
        return False, "Maze title cannot be empty."
    if len(title.strip()) > 50:
        return False, "Maze title must be 50 characters or fewer."
    try:
        size_int = int(size)
        if size_int < 5 or size_int > 30:
            return False, "Maze size must be between 5 and 30."
    except (ValueError, TypeError):
        return False, "Maze size must be a valid number."
    return True, None


def selection_sort_mazes(maze_list, key_name="steps_count", reverse=False):
    items = [dict(row) for row in maze_list]
    n = len(items)

    for i in range(n):
        selected_idx = i
        for j in range(i + 1, n):
            val_j = items[j].get(key_name) if items[j].get(key_name) is not None else 999999
            val_sel = items[selected_idx].get(key_name) if items[selected_idx].get(key_name) is not None else 999999

            if reverse:
                if val_j > val_sel:
                    selected_idx = j
            else:
                if val_j < val_sel:
                    selected_idx = j

        items[i], items[selected_idx] = items[selected_idx], items[i]

    return items