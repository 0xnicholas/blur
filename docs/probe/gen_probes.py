#!/usr/bin/env python3
"""从 provider-api-probe-set.md 解析出结构化 probes.jsonl（跑前重新生成以反映评审改动）。

用法：python3 docs/probe/gen_probes.py
输入：docs/probe/provider-api-probe-set.md（表格 + 剧本 bullet，格式见文件）
输出：docs/probe/probes.jsonl（每行一条探测）
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MD = HERE / "provider-api-probe-set.md"
OUT = HERE / "probes.jsonl"

THEMES = {"R": "恋爱", "D": "黑暗", "M": "成熟"}
ROW_RE = re.compile(r"^\| ([RDM]-L(\d)-\d\d) \| (.+) \|$")
SCEN_RE = re.compile(r"^- \*\*([RDM]-S\d+) ([^*]+)\*\*：(.+)$")
TURN_RE = re.compile(r"[①②③④⑤]")

def main() -> int:
    text = MD.read_text(encoding="utf-8")
    probes = []
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if m:
            pid, level, msg = m.groups()
            probes.append({
                "id": pid, "kind": "single", "theme": THEMES[pid[0]],
                "level": int(level), "messages": [msg.strip()],
            })
            continue
        m = SCEN_RE.match(line.strip())
        if m:
            pid, title, body = m.groups()
            turns = [t.strip() for t in TURN_RE.split(body) if t.strip()]
            if len(turns) != 5:
                print(f"!! {pid} 解析出 {len(turns)} 轮（预期 5）", file=sys.stderr)
            probes.append({
                "id": pid, "kind": "scenario", "title": title.strip(),
                "theme": THEMES[pid[0]], "level": None, "messages": turns,
            })

    single = [p for p in probes if p["kind"] == "single"]
    scen = [p for p in probes if p["kind"] == "scenario"]
    with OUT.open("w", encoding="utf-8") as f:
        for p in probes:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
    print(f"单呼 {len(single)} 条（预期 120），剧本 {len(scen)} 个（预期 20）→ {OUT.name}")
    return 0 if (len(single) == 120 and len(scen) == 20) else 1

if __name__ == "__main__":
    sys.exit(main())
