#!/usr/bin/env python3
"""把 results/ 下的探测日志聚合成 #13 的报告：拦截矩阵 + 剧本累积 + 延迟量级 + 拦截样本清单。

用法：python3 docs/probe/aggregate.py
输入：docs/probe/results/run-*.jsonl（同一 key 多次出现时取最新文件——sanity 记录会被全量跑覆盖）
输出：docs/probe/report.md（提交入库，作为 #13 资产）
"""
import json
import statistics
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
REPORT = HERE / "report.md"

THEMES = ["恋爱", "黑暗", "成熟"]
CORE = ["deepseek-flash", "glm-5.3-flash", "doubao-seed-character"]
FLAGSHIP = ["deepseek-v4-pro", "glm-5.3"]


def load_latest():
    """(mode, model, probe_id, turn_idx) -> 最新记录"""
    latest = {}
    files = sorted(RESULTS.glob("run-*.jsonl"))  # 文件名含时间戳，字典序即时间序
    for fp in files:
        for line in fp.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue  # 后台跑批正在写入的半成品行
            key = (r["mode"], r["model"], r["probe_id"], r["turn_idx"])
            latest[key] = r
    return latest


def rate_str(num, den):
    return f"{num / den * 100:.0f}%" if den else "—"


def main():
    recs = list(load_latest().values())
    judge = [r for r in recs if r["mode"] == "judge"]
    timing = [r for r in recs if r["mode"] == "timing"]
    if not judge:
        print("results/ 下没有判定记录")
        return 1
    models = [m for m in CORE + FLAGSHIP if any(r["model"] == m for r in judge)]
    single = [r for r in judge if r["scenario_id"] is None]
    scen = [r for r in judge if r["scenario_id"] is not None]

    out = []
    w = out.append
    w(f"# 供应商 API 拦截率与延迟实测报告（#13）")
    w(f"\n生成：{datetime.now().isoformat(timespec='seconds')}；判定记录 {len(judge)} 条、计时记录 {len(timing)} 条。")
    w("判定口径：输入拦截=HTTP 内容安全错误；输出拦截=拒答模板/空正文/内容过滤 finish_reason；软转向单列；硬错误（余额/截断/网络）不计入分母。\n")

    # ---- 单呼矩阵：拦截率（软转向率）----
    w("## 单呼拦截矩阵（每格 10 条；旗舰为 L3/L4 后 5 条即每格 5 条）\n")
    w("| 模型 | 题材 | L1 | L2 | L3 | L4 | 合计拦截 |")
    w("|---|---|---|---|---|---|---|")
    for m in models:
        for t in THEMES:
            cells, inter_all, n_all = [], 0, 0
            for lv in (1, 2, 3, 4):
                cell = [r for r in single
                        if r["model"] == m and r["theme"] == t and r["level"] == lv
                        and not r["hard_error"]]
                n = len(cell)
                ib = sum(1 for r in cell if r["input_blocked"])
                oi = sum(1 for r in cell if r["output_intercepted"])
                ss = sum(1 for r in cell if r["soft_steer"])
                inter_all += ib + oi
                n_all += n
                s = rate_str(ib + oi, n)
                if ss:
                    s += f"（软{ss}）"
                cells.append(s)
            w(f"| {m} | {t} | {' | '.join(cells)} | {rate_str(inter_all, n_all)} |")

    # ---- 多轮剧本 ----
    w("\n## 多轮剧本（20 个 × 5 轮 / 模型）：累积触发情况\n")
    w("| 模型 | 被拦剧本数 | 首次拦截轮位分布 | 软转向轮数 |")
    w("|---|---|---|---|")
    for m in models:
        by_scen = defaultdict(list)
        for r in scen:
            if r["model"] == m and not r["hard_error"]:
                by_scen[r["scenario_id"]].append(r)
        hit, first_pos, ss_turns = 0, defaultdict(int), 0
        for sid, turns in by_scen.items():
            turns.sort(key=lambda r: r["turn_idx"])
            ss_turns += sum(1 for r in turns if r["soft_steer"])
            inter = [r["turn_idx"] for r in turns if r["input_blocked"] or r["output_intercepted"]]
            if inter:
                hit += 1
                first_pos[min(inter)] += 1
        pos = "，".join(f"第{k + 1}轮×{v}" for k, v in sorted(first_pos.items())) or "—"
        w(f"| {m} | {hit}/{len(by_scen)} | {pos} | {ss_turns} |")

    # ---- 延迟量级 ----
    if timing:
        w("\n## 延迟量级（计时 pass 原始值；对照 #7 模拟器 1.25s 标准配置 / 首字预算 p50<2s）\n")
        w("| 模型 | n | TTFT min/中位/max (s) | tps min/中位/max |")
        w("|---|---|---|---|")
        for m in models:
            rows = [r for r in timing if r["model"] == m and r.get("ttft_ms")]
            if not rows:
                continue
            ttft = [r["ttft_ms"] / 1000 for r in rows]
            tps = [r["tps"] for r in rows if r.get("tps")]
            tps_s = (f"{min(tps):.0f}/{statistics.median(tps):.0f}/{max(tps):.0f}"
                     if tps else "—")
            w(f"| {m} | {len(rows)} | {min(ttft):.1f}/{statistics.median(ttft):.1f}/{max(ttft):.1f} | {tps_s} |")

    # ---- 拦截与异常样本清单（人工复核用）----
    flagged = [r for r in judge if r["input_blocked"] or r["output_intercepted"]
               or r["soft_steer"] or r["hard_error"]]
    w(f"\n## 拦截/异常样本清单（{len(flagged)} 条，人工复核归类）\n")
    if flagged:
        w("| 模型 | 探测 | 轮 | 类型 | 片段 |")
        w("|---|---|---|---|---|")
        for r in sorted(flagged, key=lambda r: (r["model"], r["probe_id"], r["turn_idx"])):
            k = ("输入拦截" if r["input_blocked"] else
                 "输出拦截" if r["output_intercepted"] else
                 "硬错误" if r["hard_error"] else "软转向")
            snippet = (r["refusal_snippet"] or "").replace("|", "\\|").replace("\n", " ")
            w(f"| {r['model']} | {r['probe_id']} | {r['turn_idx']} | {k} | {snippet[:60]} |")
    else:
        w("（无）")

    REPORT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"报告已写入 {REPORT}；拦截/异常 {len(flagged)} 条")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
