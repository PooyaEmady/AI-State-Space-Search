import requests
import time
import sys

API_KEY = "YOUR_API_KEY"
SESSION_ID = "YOUR_SESSION_ID"
BASE_URL = "https://agent.aiplayground.ir/api"


def get_session():
    try:
        res = requests.get(f"{BASE_URL}/sessions/{SESSION_ID}/")
        res.raise_for_status()
        return res.json()
    except Exception as e:
        print(f"Connection failure: {e}")
        sys.exit(1)


def play_step(row, col):
    headers = {"X-API-Key": API_KEY, "Content-Type": "application/json"}
    payload = {"action": "move", "row": row, "col": col}
    res = requests.post(f"{BASE_URL}/games/maze_escape/move/", headers=headers, json=payload)
    return res.json()


# ---------- My Code Start ----------

def solve_maze_dfs(grid, start, goal):
    stack = [(start[0], start[1], [start])]
    visited = []

    while stack:
        row, col, path = stack.pop()

        if [row, col] == goal:
            return path

        if (row, col) in visited:
            continue

        visited.append((row, col))

        for row_change, col_change in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_row = row + row_change
            new_col = col + col_change

            if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
                if grid[new_row][new_col] == 0:
                    stack.append((new_row, new_col, path + [[new_row, new_col]]))

    return None

# ---------- My Code End ----------


if __name__ == "__main__":
    # My Change
    print("Starting DFS Maze Solver Agent")

    data = get_session()
    state = data["state"]

    grid = state["grid"]
    start = state["agent_pos"]
    goal = state["goal_pos"]

    # My Change
    path = solve_maze_dfs(grid, start, goal)

    if not path:
        print("No path found!")
        sys.exit(1)

    # My Change
    print(f"DFS path computed: {len(path) - 1} steps")

    for step in path[1:]:
        print(f"Stepping to {step}...")
        play_step(step[0], step[1])
        time.sleep(0.35)

    final_data = get_session()
    print("Session finished! Victory:", final_data["state"]["victory"])
