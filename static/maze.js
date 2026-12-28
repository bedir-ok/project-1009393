document.addEventListener("DOMContentLoaded", () => {
    const canvas = document.getElementById("mazeCanvas");
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    const mazeId = canvas.dataset.mazeId;
    const grid = JSON.parse(canvas.dataset.mazeGrid);
    const rows = grid.length;
    const cols = grid[0].length;
    const cellSize = canvas.width / cols;

    let isSolving = false;

    function drawMaze(visitedSet = new Set(), pathSet = new Set()) {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (let r = 0; r < rows; r++) {
            for (let c = 0; c < cols; c++) {
                const key = `${r},${c}`;
                if (grid[r][c] === 1) {
                    ctx.fillStyle = "#212529";
                } else if (grid[r][c] === 2) {
                    ctx.fillStyle = "#198754";
                } else if (grid[r][c] === 3) {
                    ctx.fillStyle = "#dc3545";
                } else if (pathSet.has(key)) {
                    ctx.fillStyle = "#ffc107";
                } else if (visitedSet.has(key)) {
                    ctx.fillStyle = "#0dcaf0";
                } else {
                    ctx.fillStyle = "#ffffff";
                }

                ctx.fillRect(c * cellSize, r * cellSize, cellSize, cellSize);
                ctx.strokeStyle = "#e9ecef";
                ctx.strokeRect(c * cellSize, r * cellSize, cellSize, cellSize);
            }
        }
    }

    function findPositions() {
        let start = null;
        let goal = null;
        for (let r = 0; r < rows; r++) {
            for (let c = 0; c < cols; c++) {
                if (grid[r][c] === 2) start = [r, c];
                if (grid[r][c] === 3) goal = [r, c];
            }
        }
        return { start, goal };
    }

    async function solveWithBFS() {
        if (isSolving) return;
        isSolving = true;

        const { start, goal } = findPositions();
        if (!start || !goal) return;

        const startTime = performance.now();
        const queue = [[start]];
        const visited = new Set([`${start[0]},${start[1]}`]);
        const visitedOrder = [];
        let shortestPath = [];

        const directions = [
            [-1, 0],
            [1, 0],
            [0, -1],
            [0, 1],
            
        ];

        while (queue.length > 0) {
            const path = queue.shift();
            const [r, c] = path[path.length - 1];

            if (r === goal[0] && c === goal[1]) {
                shortestPath = path;
                break;
            }

            for (const [dr, dc] of directions) {
                const nr = r + dr;
                const nc = c + dc;
                const key = `${nr},${nc}`;

                if (
                    nr >= 0 &&
                    nr < rows &&
                    nc >= 0 &&
                    nc < cols &&
                    grid[nr][nc] !== 1 &&
                    !visited.has(key)
                ) {
                    visited.add(key);
                    visitedOrder.push(key);
                    queue.push([...path, [nr, nc]]);
                }
            }
        }

        const endTime = performance.now();
        const solveTimeMs = Math.max(1, Math.round(endTime - startTime));

        const animatedVisited = new Set();
        for (const key of visitedOrder) {
            animatedVisited.add(key);
            drawMaze(animatedVisited, new Set());
            await new Promise((resolve) => setTimeout(resolve, 15));
        }

        const pathSet = new Set(shortestPath.map(([r, c]) => `${r},${c}`));
        drawMaze(animatedVisited, pathSet);

        const stepsCount = shortestPath.length > 0 ? shortestPath.length - 1 : 0;
        document.getElementById("stepsDisplay").textContent = stepsCount;
        document.getElementById("visitedDisplay").textContent = visited.size;
        document.getElementById("timeDisplay").textContent = `${solveTimeMs} ms`;

        await fetch(`/save_solution/${mazeId}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                steps_count: stepsCount,
                visited_nodes: visited.size,
                solve_time_ms: solveTimeMs
            })
        });

        isSolving = false;
    }

    drawMaze();

    document.getElementById("solveBtn").addEventListener("click", solveWithBFS);
    document.getElementById("resetBtn").addEventListener("click", () => {
        if (!isSolving) drawMaze();
    });
});