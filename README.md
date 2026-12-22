# AI State-Space Search

[فارسی](README.fa.md) | **English**

This repository is where I keep my Python solutions for the **State-Space & Classical Search Curriculum** on AI Playground. I work through small game challenges to understand how search algorithms behave, not just memorize their names.

## What I'm learning

The curriculum has **10 stages in 4 sections**:

| Stage | Challenge | Search method | Code |
|---|---|---|---|
| 1-1 | Vacuum World Clean-up | BFS | ✅ Included |
| 1-2 | Acyclic Maze Escape | DFS | ✅ Included |
| 2-1 | Network Packet Routing | UCS | ⏳ Not added yet |
| 2-2 | Infinite Abyss & Traps | IDS / DLS | ⏳ Not added yet |
| 2-3 | Romania City Tour | Bidirectional Search | ⏳ Not added yet |
| 3-1 | 8-Puzzle Tile Slider | A* | ⏳ Not added yet |
| 3-2 | Bucharest Highway Navigation | Greedy Best-First / A* | ⏳ Not added yet |
| 3-3 | Firefighter Rescue | Weighted A* | ⏳ Not added yet |
| 4-1 | Drone Radar 3D Interception | Beam Search | ⏳ Not added yet |
| 4-2 | 15-Puzzle Deep Heuristics | IDA* / RBFS | ⏳ Not added yet |

**Progress note:** My last recorded platform result was **3/10 stages cleared (30%)**. This repository currently contains code for **2 stages**; the UCS solution has not been added yet.

## First two projects

- **[Vacuum World — BFS](01-Foundations-and-Uninformed-Search/01-Vacuum-World-BFS/README.md):** I search for the shortest sequence of actions needed to clean every dirty room. BFS checks shorter action sequences first when every action has the same cost.
- **[Acyclic Maze — DFS](01-Foundations-and-Uninformed-Search/02-Acyclic-Maze-DFS/README.md):** I explore a maze using a stack until I find a valid path. DFS can find a path, but it does not promise the shortest one.

## How I run a stage

1. Install **Python 3.10+**.
2. From the repository root, install the dependency:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Open that stage's `main.py`, and put **your own** API key and session ID in place of the placeholders **only in your local copy**.
4. Run the script from the stage folder:
   ```bash
   python main.py
   ```

> **Do not upload real credentials.** The repository intentionally uses `YOUR_API_KEY` and `YOUR_SESSION_ID`. If you enter actual values locally, restore placeholders before committing.

## How the code is organized

Each challenge has its own folder, Python file, and two guides (`README.md` for English and `README.fa.md` for Persian). I keep the original API/game setup, while the parts marked `My Code` and `My Changes` show the search logic and integration I worked on.

The code is based on the starter scripts provided by [AI Playground](https://agent.aiplayground.ir/) and is not an official project of the platform.
