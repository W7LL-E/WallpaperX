# -*- coding: utf-8 -*-
"""每天把队列里的下一张壁纸复制为 daily/today.jpg（固定文件名、内容每天变）。

- 队列：index.json 全部图片索引随机洗牌，一轮内绝不重复。
- 游标：daily/state.json 记录位置，到末尾重新洗牌（且避免与上一张连续重复）。
- 幂等：同一天重复运行不会多推进（除非传 --force）。
"""
import datetime as dt
import json
import os
import random
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DAILY_DIR = os.path.join(REPO_ROOT, "extra", "daily")
ROOT = REPO_ROOT
STATE_PATH = os.path.join(DAILY_DIR, "state.json")
TODAY_JSON = os.path.join(DAILY_DIR, "today.json")
TODAY_JPG = os.path.join(DAILY_DIR, "today.jpg")

CN_TZ = dt.timezone(dt.timedelta(hours=8))
today = dt.datetime.now(CN_TZ).strftime("%Y-%m-%d")
force = "--force" in sys.argv

os.makedirs(DAILY_DIR, exist_ok=True)
state = {}
if os.path.exists(STATE_PATH):
    with open(STATE_PATH, encoding="utf-8") as f:
        state = json.load(f)

if state.get("last_date") == today and not force:
    print(f"Already updated for {today}, skip.")
    sys.exit(0)

with open(os.path.join(REPO_ROOT, "index.json"), encoding="utf-8") as f:
    images = json.load(f)["images"]
n = len(images)

rng = random.Random()
queue = state.get("queue") or []
cursor = state.get("cursor", 0)
round_no = state.get("round", 1)

# 队列缺失、损坏或图片总数变了 -> 重建
if len(queue) != n or sorted(queue) != list(range(n)):
    queue = list(range(n))
    rng.shuffle(queue)
    cursor = 0
    round_no = 1

# 一轮用完 -> 重新洗牌开始下一轮，避免跨轮首尾相同
if cursor >= n:
    last_idx = state.get("last_index", -1)
    queue = list(range(n))
    rng.shuffle(queue)
    if queue[0] == last_idx and n > 1:
        queue[0], queue[1] = queue[1], queue[0]
    cursor = 0
    round_no += 1

idx = queue[cursor]
item = images[idx]
src = os.path.join(ROOT, item["path"])
shutil.copyfile(src, TODAY_JPG)

new_cursor = cursor + 1
state_out = {
    "last_date": today,
    "last_index": idx,
    "queue": queue,
    "cursor": new_cursor,
    "round": round_no,
}
with open(STATE_PATH, "w", encoding="utf-8") as f:
    json.dump(state_out, f, ensure_ascii=False, indent=2)

cdn = f"https://cdn.jsdelivr.net/gh/{os.environ.get('GITHUB_REPOSITORY', 'W7LL-E/WallpaperX')}"
meta = {
    "date": today,
    "dayIndex": (round_no - 1) * n + new_cursor,  # 累计第几天（不重复序号）
    "round": round_no,
    "cycleSize": n,
    "remainingInCycle": n - new_cursor,
    "title": item.get("title", ""),
    "group": item.get("group", ""),
    "width": item.get("width"),
    "height": item.get("height"),
    "path": item["path"],
    "wallpaper": "https://github.com/W7LL-E/WallpaperX/raw/main/extra/daily/today.jpg",
    "originalUrl": f"{cdn}@main/{item['path']}",
    "sourcePage": item.get("sourcePage", ""),
}
with open(TODAY_JSON, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)

print(f"{today}: {item['path']} ({item.get('title','')}) round={round_no} pos={new_cursor}/{n}")
