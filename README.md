# Maze Generator & Solver

**Student Name:** Muahmmed Bedirhan Okur  
**Student ID:** 1009393  
**Video Demo:** [Watch Demo Video on YouTube](PASTE_YOUR_YOUTUBE_UNLISTED_LINK_HERE)

---

## Project Overview

**Maze Generator & Solver** is a full-stack web application built with Python, Flask, SQLite, HTML5 Canvas, and JavaScript. Authenticated users can generate custom grid-based mazes of varying sizes, save them to a relational database, visualize the Breadth-First Search (BFS) pathfinding algorithm in real time, and track performance statistics across all solved mazes.

---

## How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the SQLite database:**
   ```bash
   sqlite3 maze.db < schema.sql
   ```

3. **Start the Flask server:**
   ```bash
   flask run
   ```

4. Open your browser and navigate to `http://127.0.0.1:5000`.

---

## Project File Structure

* **`app.py`**: Main Flask application handling user authentication (`/register`, `/login`, `/logout`), maze CRUD routes (`/`, `/create`, `/maze/<id>`, `/rename/<id>`, `/delete/<id>`), solution saving (`/save_solution/<id>`), and statistics (`/stats`).
* **`helpers.py`**: Contains helper utilities including `login_required`, `apology` error rendering, procedural maze grid generation, and sorting helpers.
* **`schema.sql`**: SQLite database schema defining three relational tables (`users`, `mazes`, and `solutions`) with primary and foreign key constraints.
* **`requirements.txt`**: Lists required Python packages (`Flask`, `Flask-Session`, `cs50`, `Werkzeug`).
* **`static/maze.js`**: Renders the maze grid on an HTML5 `<canvas>`, runs the Breadth-First Search (BFS) algorithm step-by-step with visual animation, measures execution time, and sends solution metrics to the backend via `fetch`.
* **`static/styles.css`**: Standalone custom CSS stylesheet providing responsive layout, navigation bar, form controls, tables, and button styles.
* **`templates/`**: Jinja2 HTML templates (`layout.html`, `index.html`, `create.html`, `maze.html`, `stats.html`, `login.html`, `register.html`).
* **`AI_Log.md`**: Detailed log documenting how AI assistance was used and verified during development.

---

## Design & Technical Decisions

* **Database Normalization:** Separated maze structures (`mazes`) from solving metrics (`solutions`) using foreign keys (`user_id` and `maze_id`) with `ON DELETE CASCADE` so deleting a user or maze automatically cleans up related records.
* **Algorithm Choice (BFS):** Breadth-First Search was selected because it explores nodes layer by layer and guarantees finding the shortest possible path on an unweighted grid, making it ideal for visual step-by-step animation on HTML5 Canvas.
* **Security:** Passwords are never stored in plain text; `werkzeug.security` hashes passwords upon registration, and all user-specific routes verify ownership via `session["user_id"]`.
