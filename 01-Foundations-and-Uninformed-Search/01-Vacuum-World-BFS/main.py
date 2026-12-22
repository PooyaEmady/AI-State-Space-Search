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


def play_action(action):
    headers = {"X-API-Key": API_KEY, "Content-Type": "application/json"}
    payload = {"action": action}
    res = requests.post(f"{BASE_URL}/games/vacuum_world/move/", headers=headers, json=payload)
    res.raise_for_status()
    return res.json()


# ---------- My Code Start ----------

def bfs(position, dirty_rooms, size):
    queue = [(position, dirty_rooms, [])]
    visited = []

    while queue:
        current_position, current_dirty, path = queue.pop(0)

        if not current_dirty:
            return path

        if (current_position, current_dirty) in visited:
            continue

        visited.append((current_position, current_dirty))

        if current_position in current_dirty:
            new_dirty = current_dirty.copy()
            new_dirty.remove(current_position)
            queue.append((current_position, new_dirty, path + ["suck"]))

        if current_position > 0:
            queue.append((current_position - 1, current_dirty, path + ["left"]))

        if current_position < size - 1:
            queue.append((current_position + 1, current_dirty, path + ["right"]))

    return []

# ---------- My Code End ----------


if __name__ == "__main__":
    print("Starting Vacuum World BFS Agent")

    while True:
        data = get_session()
        state = data["state"]

        if state.get("game_over"):
            print("Victory:", state.get("victory"))
            print("Total Moves:", state.get("moves_count"))
            print("Score:", state.get("score"))
            break

        # ---------- My Changes Start ----------

        position = state["agent_pos"]
        dirty_rooms = state.get("dirty_cells", [])
        size = state["grid_size"]

        path = bfs(position, dirty_rooms, size)

        if not path:
            break

        action = path[0]

        # ---------- My Changes End ----------

        print("Action:", action)
        play_action(action)
        time.sleep(0.35)
