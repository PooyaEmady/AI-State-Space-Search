# AI State-Space Search

**Classical AI search algorithms implemented in Python through interactive game challenges.**

این مخزن شامل تمرین‌های درس هوش مصنوعی دربارهٔ الگوریتم‌های جست‌وجو در فضای حالت است. هر مرحله در پوشهٔ جداگانه قرار دارد و توضیح فارسی و انگلیسی دارد.

## Progress / وضعیت پیشرفت

| Section / بخش | Stage / مرحله | Algorithm / الگوریتم | Status / وضعیت |
|---|---|---|---|
| 1 — Foundations & Uninformed Search | 1-1 Vacuum World Clean-up | BFS | ✅ Code included / کد موجود |
| 1 — Foundations & Uninformed Search | 1-2 Acyclic Maze Escape | DFS | ✅ Code included / کد موجود |
| 2 — Advanced Uninformed Search | 2-1 Network Packet Routing | UCS | ⏳ Not uploaded yet / هنوز اضافه نشده |
| 2 — Advanced Uninformed Search | 2-2 Infinite Abyss & Traps | IDS / DLS | ⏳ Not uploaded yet |
| 2 — Advanced Uninformed Search | 2-3 Romania City Tour | Bidirectional Search | 🔒 Not uploaded yet |
| 3 — Heuristic Search & A* | 3-1 8-Puzzle Tile Slider | A* | 🔒 Not uploaded yet |
| 3 — Heuristic Search & A* | 3-2 Bucharest Highway Navigation | Greedy / A* | 🔒 Not uploaded yet |
| 3 — Heuristic Search & A* | 3-3 Firefighter Rescue | Weighted A* | 🔒 Not uploaded yet |
| 4 — Memory-Bounded Search | 4-1 Drone Radar 3D Interception | Beam Search | 🔒 Not uploaded yet |
| 4 — Memory-Bounded Search | 4-2 15-Puzzle Deep Heuristics | IDA* / RBFS | 🔒 Not uploaded yet |

> **Note / نکته:** وضعیت سایت در زمان ثبت این نسخه ۳ مرحلهٔ تکمیل‌شده از ۱۰ مرحله است، اما فقط کد دو مرحلهٔ ۱-۱ و ۱-۲ در این نسخه قرار گرفته است. Stage 2-1 بعد از دریافت کد اضافه می‌شود.

## Setup / راه‌اندازی

1. Install Python 3.10+ / پایتون نسخهٔ ۳٫۱۰ یا جدیدتر نصب کنید.
2. Install dependencies / وابستگی‌ها را نصب کنید:
   ```bash
   python -m pip install -r requirements.txt
   ```
3. Open the desired stage's `main.py` and replace `YOUR_API_KEY` and `YOUR_SESSION_ID` with your own credentials **locally**. / در فایل مرحله، مقادیر آزمایشی را فقط روی سیستم خودتان جایگزین کنید.
4. Run from that stage's folder / از پوشهٔ همان مرحله اجرا کنید:
   ```bash
   python main.py
   ```

**Security / امنیت:** Never commit real API keys, session IDs, or active credentials to GitHub. For a public repository, leave the placeholders in the shared file. / کلید واقعی و شناسهٔ نشست را در مخزن عمومی قرار ندهید.

## Code ownership / بخش‌های پیاده‌سازی

The original game/API scaffolding is retained. Custom search logic is marked with `My Code Start/End`, and integration edits with `My Changes`. / ساختار اولیهٔ ارتباط با بازی حفظ شده و بخش‌های الگوریتمی و تغییرات با کامنت مشخص شده‌اند.

## Source / منبع تمرین‌ها

Game curriculum: [AI Playground](https://agent.aiplayground.ir/). This is an educational implementation, not an official project of the platform. / این مخزن یک پیاده‌سازی آموزشی است و پروژهٔ رسمی سایت نیست.
