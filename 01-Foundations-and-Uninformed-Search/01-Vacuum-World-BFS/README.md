# Stage 1-1 — Vacuum World Clean-up (BFS)

**EN:** Clean all dirty rooms with the fewest actions (`left`, `right`, `suck`) using Breadth-First Search. A state contains the agent position and remaining dirty rooms. The FIFO queue explores action sequences in increasing length; `visited` prevents revisiting processed states.

**FA:** در این مرحله باید همهٔ خانه‌های کثیف را با کمترین تعداد حرکت تمیز کنم. در BFS هر حالت شامل موقعیت عامل و فهرست خانه‌های کثیف باقی‌مانده است. صف باعث می‌شود مسیرهای کوتاه‌تر زودتر بررسی شوند و `visited` از تکرار حالت‌ها جلوگیری می‌کند.

- **Goal / هدف:** `not current_dirty`
- **Possible actions / اعمال:** `suck`, `left`, `right`
- **Complexity / پیچیدگی:** Time `O(b^d)` and space `O(b^d)` in the standard BFS search-tree model; actual runtime also depends on list operations in this implementation. / زمان و حافظهٔ BFS در مدل درخت جست‌وجو به‌صورت کلی `O(b^d)` است.
- **My additions / بخش‌های افزودهٔ من:** `bfs(...)` and the main-loop block under `My Changes`.
- **Observed run / اجرای ثبت‌شده:** `Victory: True`, `Total Moves: 3` (`suck → right → suck`) in the previously tested session; results depend on the game state.

**Run / اجرا:** Set your own local credentials in `main.py`, then use `python main.py`.
