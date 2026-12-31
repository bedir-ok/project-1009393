
# AI Usage Log

**Student Name:** Muhammed Bedirhan Okur  
**Student ID:** 1009393  
**Project:** Maze Generator & Solver  

In accordance with the course guidelines, this document records how AI tools (Google Gemini) were used during the development of this project. All application code was written by me (Bedirhan Okur). AI was used strictly as an educational assistant to help translate English instructions, provide ideas on the order and structure of writing code, debug errors, and guide me when I got stuck.

---

## 1. Planning & Code Ordering
* **Area:** Overall Project Structure (`schema.sql`, `helpers.py`, `app.py`, `templates/`)
* **How AI Was Used:** Helped me understand the project requirements by translating instructions and gave me ideas on the logical order to build the project step-by-step (starting from database tables, then authentication, and finally maze features).
* **Verification:** I wrote the files following this step-by-step plan and tested each module locally before moving to the next step.

## 2. Database & Backend Debugging
* **Area:** `schema.sql` and `app.py`
* **How AI Was Used:** Assisted in identifying and fixing errors I encountered while connecting the SQLite database (`no such table: users` and template path issues) and gave ideas on how to organize the Flask routes.
* **Verification:** Recreated the database via `sqlite3 maze.db < schema.sql` and verified all login, registration, and CRUD operations in my browser.

## 3. Maze Canvas & BFS Troubleshooting
* **Area:** `static/maze.js`
* **How AI Was Used:** Helped me debug an issue in the Breadth-First Search (BFS) code I wrote, pointing out a missing downward direction (`[1, 0]`) and a syntax comma error that stopped the solver from running.
* **Verification:** Corrected the direction array in `maze.js` and tested the BFS solver on multiple grid sizes (10x10 to 25x25).

## 4. Frontend Styling & Language Support
* **Area:** `templates/layout.html` and `static/styles.css`
* **How AI Was Used:** Helped diagnose why my external CSS link was not loading and gave ideas on how to organize clean CSS rules in `styles.css` for the navbar, tables, and buttons.
* **Verification:** Saved and refreshed all pages locally to confirm the layout and styling worked properly.

## 5. Git Workflow & Submission Guidance
* **Area:** GitHub Repository (`project-1009393`) and Packaging
* **How AI Was Used:** Translated submission rules into Turkish and guided me on how to organize regular commits in GitHub Desktop, set the repository to public, and prepare the final ZIP file.