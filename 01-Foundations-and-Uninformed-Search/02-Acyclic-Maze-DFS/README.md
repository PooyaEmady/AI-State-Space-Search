# Stage 1-2 — Acyclic Maze Escape (DFS)

[فارسی](README.fa.md) | **English**

## What is the problem?

I need to find a route from the starting cell to the goal in a maze containing walls and dead ends. My code needs to avoid walking outside the grid or through a wall.

## Why I used DFS

**Depth-First Search (DFS)** follows one branch as far as it can, then explores another if necessary. It fits this task because I need **a valid route**, not necessarily the shortest route.

## My implementation

I wrote `solve_maze_dfs(...)` using a **stack**. Each stack item keeps `row`, `col`, and the path to that cell. `stack.pop()` takes the **last** item (LIFO).

For every cell, the solver:
1. checks whether it reached the goal;
2. skips the cell if it was visited before;
3. checks four directions (up, down, left, right);
4. adds neighbors only if they are inside the grid and `grid[new_row][new_col] == 0`.

After DFS returns a path, the main program sends each step to the game.

## Things I learned

- A stack is what makes this an iterative DFS rather than a recursive one.
- `visited` prevents processing the same cell repeatedly.
- Checking boundaries is necessary before reading a grid cell.
- DFS does **not** guarantee the shortest path.
- My simple implementation stores complete paths and uses a list for `visited`, so its practical cost is higher than an optimized DFS with parent pointers and a set.

## Run

Install dependencies from the repository root using `python -m pip install -r requirements.txt`. Set the credentials **locally only**, then run `python main.py` from this folder.

**Recorded result:** `DFS path computed: 18 steps` in a previous game session. The number of steps depends on the maze.

**Code notes:** The DFS function is between `My Code Start/End`, and additional integration lines are marked `My Change`. The API helpers come from the starter code.

## Quick concept questions

**1. Why did I choose DFS?**  
This stage needs a valid way out of the maze. DFS can find one by exploring branches, but it does not guarantee the shortest route.

**2. How does a stack behave?**  
It is LIFO: the last cell added is the first one removed. That makes DFS continue down a branch before trying other saved options.

**3. How are DFS and BFS different?**  
DFS goes deeper into a branch first, usually with a stack. BFS checks shallower states first, using a queue.

**4. Why do I check `visited` and grid boundaries?**  
`visited` prevents processing cells again. The boundary check prevents accessing invalid grid indices.

**5. What happens at a dead end?**  
When there are no new cells to explore from that branch, the algorithm continues with other cells already stored in the stack.

**6. Why do I send `path[1:]` to the game?**  
The first entry is the starting cell, where the agent already is. I only need to send the later positions as moves.

**7. Will this DFS implementation give me the shortest path?**  
No. DFS finds a route, not necessarily a minimum-step route. BFS is a better fit for shortest paths in a maze with equal move costs.
