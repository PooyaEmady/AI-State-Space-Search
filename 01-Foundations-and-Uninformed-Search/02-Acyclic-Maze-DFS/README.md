# Stage 1-2 — Acyclic Maze Escape (DFS)

**EN:** Find a valid route through a maze using iterative Depth-First Search. The `stack` stores the current cell and the path to it. The solver checks bounds and open cells (`0`), and uses `visited` to avoid exploring processed positions.

**FA:** در این مرحله از DFS غیر‌بازگشتی برای پیدا کردن یک مسیر از نقطهٔ شروع تا هدف استفاده کردم. `stack` موقعیت فعلی و مسیر طی‌شده را نگه می‌دارد؛ شرط مرزها از خروج از جدول جلوگیری می‌کند و `visited` مانع تکرار بررسی خانه‌ها می‌شود.

- **Goal / هدف:** `[row, col] == goal`
- **Neighbors / همسایه‌ها:** up, down, left, right / بالا، پایین، چپ، راست
- **Complexity / پیچیدگی:** Typical DFS graph traversal `O(V+E)` with a visited set and adjacency traversal; **this exact code** uses a list for `visited` and copies paths, so its practical cost can be higher. / DFS استاندارد در گراف `O(V+E)` است، ولی این پیاده‌سازی به‌خاطر لیست `visited` و کپی‌کردن مسیرها هزینهٔ بیشتری دارد.
- **My additions / بخش‌های افزودهٔ من:** `solve_maze_dfs(...)` and the integration lines marked `My Change`.
- **Observed run / اجرای ثبت‌شده:** `DFS path computed: 18 steps` in a previously tested session; route length depends on the maze, and DFS does not guarantee the shortest path.

**Run / اجرا:** Set your own local credentials in `main.py`, then use `python main.py`.
