# AI Usage Log

**Student Name:** Bedirhan Okur  
**Student ID:** 1009393  
**Project:** Maze Generator & Solver  

In accordance with the course guidelines, this document records how AI tools (Google Gemini) were used as an assistant during the development and debugging of this project. All code was reviewed, tested, and verified locally.

---

## 1. Database Design & Backend Structure
* **Area:** `schema.sql` and `app.py`
* **How AI Was Used:** Assisted in structuring the relational SQLite database schema (`users`, `mazes`, `solutions`) with foreign keys and verifying Flask route logic for user authentication (`register`, `login`, `logout`) and CRUD operations.
* **Verification:** Tested database creation via `sqlite3 maze.db < schema.sql` and verified all SQL queries and session protections in the browser.

## 2. Maze Generation & BFS Pathfinding Algorithm
* **Area:** `helpers.py` and `static/maze.js`
* **How AI Was Used:** Helped debug a missing direction array element (`[1, 0]`) in `static/maze.js` that prevented the Breadth-First Search (BFS) algorithm from traversing downward on the HTML5 Canvas.
* **Verification:** Fixed the syntax in `maze.js` and tested BFS pathfinding across multiple grid sizes (10x10 to 25x25) to confirm shortest path calculation and database metric logging.

## 3. Frontend Layout & Custom CSS Styling
* **Area:** `templates/layout.html` and `static/styles.css`
* **How AI Was Used:** Diagnosed a broken external Bootstrap CDN link in `layout.html` and helped write clean, standalone CSS rules in `static/styles.css` for the navigation bar, forms, tables, and buttons.
* **Verification:** Reloaded all pages (`index`, `create`, `maze`, `stats`, `login`, `register`) locally to ensure consistent styling and responsive layout.

## 4. Git Workflow & Submission Preparation
* **Area:** GitHub repository (`project-1009393`) and project structure
* **How AI Was Used:** Guided step-by-step Git commit organization, repository visibility settings, and cleanup of temporary cache files (`__pycache__`, `flask_session`) prior to packaging.