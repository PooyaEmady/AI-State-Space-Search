# Stage 1-1 — Vacuum World Clean-up (BFS)

[فارسی](README.fa.md) | **English**

## What is the problem?

My agent moves through a line of rooms. Some are dirty. It can move `left`, move `right`, or `suck` to clean its current room. The goal is to clean everything using **as few actions as possible**.

## Why I used BFS

**Breadth-First Search (BFS)** explores shorter action sequences before longer ones. Because each move costs one action here, the first solution BFS finds has the minimum number of actions.

Each state in my code is made of:
- `position`: the agent's current location;
- `dirty_rooms`: rooms that still need cleaning;
- `path`: actions taken to reach this state.

## My implementation

In `bfs(...)`, I start by putting the initial state into `queue`. I remove the first item using `pop(0)` so the queue behaves as **FIFO**. If no dirty rooms remain, I return the path. Otherwise, I use `visited` to skip states I've already processed, then add possible `suck`, `left`, and `right` actions.

The main loop reads the live game state, calls BFS again, and sends **only the first action** in the returned plan. After the game updates, it plans again.

### Things I learned

- BFS is a good choice when the task asks for a minimum number of equal-cost actions.
- The same position with different dirty rooms is a **different state**.
- `visited` avoids repeated work; the queue controls exploration order.
- This code uses Python lists for both `queue` and `visited`. It is easy to understand, but not the fastest possible version.

## Run

Install the dependencies from the repository root with `python -m pip install -r requirements.txt`. Fill in the credential placeholders **locally only**, then run `python main.py` from this folder.

**Recorded result:** `Victory: True`, `Total Moves: 3` — `suck → right → suck`. Other game states can produce different results.

**Code notes:** My BFS implementation is between `My Code Start/End`, and the game-loop edits are between `My Changes Start/End`. The initial API functions come from the provided starter script.

## Quick concept questions

**1. Why is BFS a good fit here?**  
Every action has the same cost, and I want the fewest actions needed to clean all rooms. BFS explores plans in order of their length.

**2. How is a queue different from a stack?**  
A queue is FIFO (first in, first out), so BFS expands older entries first. A stack is LIFO (last in, first out), which is useful for DFS.

**3. Why isn't the agent's position enough to identify a state?**  
The agent might stand in the same room while a different set of rooms is still dirty. I need both position and remaining dirt.

**4. Why do I use `visited`?**  
It prevents processing the same state repeatedly and saves unnecessary exploration.

**5. Why does the main loop execute only `path[0]`?**  
After each action, I fetch the actual game state and plan again based on that updated state.

**6. Does BFS always find the optimal solution?**  
Not in every problem. It finds a minimum-step solution when actions have equal costs; with different costs, UCS can be a better choice.
