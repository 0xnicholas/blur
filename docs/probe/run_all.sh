#!/usr/bin/env bash
# #13 全量探测：core 判定 → core 计时 → 旗舰判定 → 旗舰计时。
# core 三模型按供应商并行（进程内串行，跨进程无共享限速）；旗舰两模型串行。
# 结果落在 docs/probe/results/（gitignore），~1440 次调用，预估总花费 < ¥10。
set -uo pipefail
cd "$(dirname "$0")/../.."

wave() {
  local desc="$1"; shift
  echo "=== $(date +%H:%M:%S) $desc ==="
  local pids=()
  for args in "$@"; do
    python3 docs/probe/run_probe.py $args &
    pids+=($!)
    sleep 1
  done
  local rc=0 p
  for p in "${pids[@]}"; do wait "$p" || rc=1; done
  echo "=== $(date +%H:%M:%S) $desc 结束 ==="
  return $rc
}

wave "core 判定 pass" "--model deepseek-flash" "--model glm-5.3-flash" "--model doubao-seed-character"
wave "core 计时 pass" "--model deepseek-flash --timing" "--model glm-5.3-flash --timing" "--model doubao-seed-character --timing"
wave "旗舰判定 pass" "--tier flagship"
wave "旗舰计时 pass" "--tier flagship --timing"
echo "全部完成"
