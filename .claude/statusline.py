"""Claude Code statusLine — 显示 目录 | 模型 | 上下文"""
import sys, json, os

# Windows GBK 终端强制 UTF-8
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DEBUG = os.environ.get("STATUSLINE_DEBUG", "0") == "1"

def fmt_bar(pct):
    filled = int(pct / 10)
    bar = "".join("█" if i < filled else "░" for i in range(10))
    return f"{pct}% [{bar}]"

try:
    raw = sys.stdin.read().strip()
    data = json.loads(raw) if raw else {}
except Exception:
    data = {}

if DEBUG:
    with open(os.path.expanduser("~/.claude/statusline_debug.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

cwd = os.path.basename(os.getcwd())

# model
model = data.get("model", "") or data.get("active_model", "") or "?"

# context — Claude Code statusLine stdin 实际字段
used = data.get("used_tokens") or data.get("input_tokens") or 0
limit = data.get("context_window") or data.get("max_tokens") or 0

# 也可能包在顶层 usage / context 子对象里
for sub_key in ("usage", "context", "tokens"):
    sub = data.get(sub_key)
    if isinstance(sub, dict):
        used = used or sub.get("used_tokens") or sub.get("input_tokens") or sub.get("used") or 0
        limit = limit or sub.get("max_tokens") or sub.get("context_window") or sub.get("limit") or 0

# 兜底：从顶层所有 key 中再扫一遍
if not used or not limit:
    for k, v in data.items():
        if isinstance(v, (int, float)) and v > 0:
            kl = k.lower()
            if not used and any(w in kl for w in ("used", "input_token")):
                used = int(v)
            if not limit and any(w in kl for w in ("max", "limit", "window", "context_window")):
                limit = int(v)

if not limit:
    limit = 200000

pct = int(max(0, limit - used) / max(1, limit) * 100)
print(f" {cwd} │ {model} │ {fmt_bar(pct)} ")
