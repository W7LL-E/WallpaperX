# -*- coding: utf-8 -*-
"""每日壁纸队列脚本（各专区独立洗牌队列，一轮内绝不重复）：
- --mode all    （默认，综合混抽，NASA+SpaceX） -> extra/daily/today.jpg
- --mode nasa   （NASA 专区）                  -> extra/nasa_daily/nasa.jpg
- --mode spacex （SpaceX 专区）                -> extra/spacex_daily/spacex.jpg
- --mode dark   （深色专区）                    -> extra/dark_daily/dark.jpg

幂等：同一天重复运行不会多推进（除非传 --force）。
"""
import datetime as dt
import json
import os
import random
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
mode = "all"
if "--mode" in sys.argv and sys.argv.index("--mode") + 1 < len(sys.argv):
    m = sys.argv[sys.argv.index("--mode") + 1]
    if m in ("all", "main", "nasa", "spacex", "dark"):
        mode = "all" if m == "main" else m
force = "--force" in sys.argv

if mode == "all":
    DAILY_DIR = os.path.join(REPO_ROOT, "extra", "daily")
    OUT_NAME = "today"
else:
    DAILY_DIR = os.path.join(REPO_ROOT, "extra", f"{mode}_daily")
    OUT_NAME = mode

FIXED_URL = f"https://w7ll-e.github.io/WallpaperX/{OUT_NAME}.jpg"
STATE_PATH = os.path.join(DAILY_DIR, "state.json")
TODAY_JSON = os.path.join(DAILY_DIR, f"{OUT_NAME}.json")
TODAY_JPG = os.path.join(DAILY_DIR, f"{OUT_NAME}.jpg")

CN_TZ = dt.timezone(dt.timedelta(hours=8))
today = dt.datetime.now(CN_TZ).strftime("%Y-%m-%d")

os.makedirs(DAILY_DIR, exist_ok=True)
state = {}
if os.path.exists(STATE_PATH):
    with open(STATE_PATH, encoding="utf-8") as f:
        state = json.load(f)

if state.get("last_date") == today and not force:
    print(f"[{mode}] Already updated for {today}, skip.")
    sys.exit(0)

with open(os.path.join(REPO_ROOT, "index.json"), encoding="utf-8") as f:
    images = json.load(f)["images"]

if mode == "all":
    pool_indices = [i for i, x in enumerate(images) if x.get("group") != "dark"]
else:
    pool_indices = [i for i, x in enumerate(images) if x.get("group") == mode]

n = len(pool_indices)
rng = random.Random()
queue = state.get("queue") or []
cursor = state.get("cursor", 0)
round_no = state.get("round", 1)
last_idx = state.get("last_index", -1)
recent = state.get("recent", [])

# 队列缺失/损坏/池子变化 -> 重洗剩余未用图片，避免刚看过的又立刻出现
if sorted(queue) != sorted(pool_indices) or cursor > len(queue):
    used = set(queue[:cursor]) if cursor <= len(queue) else set()
    unused = [i for i in pool_indices if i not in used]
    if len(unused) < max(5, n // 10):
        unused = list(pool_indices)
        round_no += 1
    rng.shuffle(unused)
    # 把最近用过的排到最后面
    avoid = set(recent[-10:]) | {last_idx}
    front = [i for i in unused if i not in avoid]
    back = [i for i in unused if i in avoid]
    queue = front + back
    cursor = 0

# 一轮用完 -> 重新洗牌开始下一轮，避免跨轮首尾相同
if cursor >= n:
    queue = list(pool_indices)
    rng.shuffle(queue)
    if queue[0] == last_idx and n > 1:
        queue[0], queue[1] = queue[1], queue[0]
    cursor = 0
    round_no += 1

idx = queue[cursor]
item = images[idx]
src = os.path.join(REPO_ROOT, item["path"])
shutil.copyfile(src, TODAY_JPG)

new_cursor = cursor + 1
new_recent = (recent + [idx])[-20:]
state_out = {
    "last_date": today,
    "last_index": idx,
    "queue": queue,
    "cursor": new_cursor,
    "round": round_no,
    "recent": new_recent,
}
with open(STATE_PATH, "w", encoding="utf-8") as f:
    json.dump(state_out, f, ensure_ascii=False, indent=2)

cdn = f"https://cdn.jsdelivr.net/gh/{os.environ.get('GITHUB_REPOSITORY', 'W7LL-E/WallpaperX')}"
meta = {
    "mode": mode,
    "date": today,
    "dayIndex": (round_no - 1) * n + new_cursor,
    "round": round_no,
    "cycleSize": n,
    "remainingInCycle": n - new_cursor,
    "title": item.get("title", ""),
    "group": item.get("group", ""),
    "width": item.get("width"),
    "height": item.get("height"),
    "path": item["path"],
    "wallpaper": FIXED_URL,
    "originalUrl": f"{cdn}@main/{item['path']}",
    "sourcePage": item.get("sourcePage", ""),
}
with open(TODAY_JSON, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print(f"[{mode}] {today}: {item['path']} ({item.get('title','')}) round={round_no} pos={new_cursor}/{n}")
