#!/bin/sh
# GitHub 热榜自动刷新
#
# 设计要点（都踩过坑）:
#  1. 跑之前先看有没有 whisper-cli 在抢 CPU —— 本沙箱只有 8 核，
#     之前实测 whisper 跑满会把整个 shell 拖死约 40 分钟。
#  2. 有冲突时不是简单放弃，而是「最多等 N 次」，避免整天不刷新。
#  3. 全部输出追加到 refresh.log，便于事后查为什么没刷新。
#  4. 刷新是「先落临时目录、成功后原子替换」，避免中途失败留下半个 index.html。

set -u
DIR=/var/minis/workspace/gh-rank
SHARED=/var/minis/shared/gh-rank
LOG=$DIR/refresh.log
LOCK=$DIR/.refresh.lock

# 防重入：上一次还没跑完就跳过
if [ -f "$LOCK" ]; then
  # 锁超过 3 小时视为残留
  if [ -n "$(find "$LOCK" -mmin +180 2>/dev/null)" ]; then
    rm -f "$LOCK"
  else
    echo "$(date '+%F %T') 上一次刷新仍在进行，跳过" >> "$LOG"
    exit 0
  fi
fi
touch "$LOCK"
trap 'rm -f "$LOCK"' EXIT INT TERM

echo "=========== $(date '+%F %T') 开始刷新 ===========" >> "$LOG"

cd "$DIR" || exit 1

# 等 CPU 空闲：最多等 6 次 × 5 分钟 = 30 分钟
n=0
while [ "$n" -lt 6 ]; do
  if ! pgrep -f whisper-cli > /dev/null 2>&1; then
    break
  fi
  n=$((n + 1))
  echo "  whisper-cli 占用 CPU，等待中（第 $n/6 次）" >> "$LOG"
  sleep 300
done

if pgrep -f whisper-cli > /dev/null 2>&1; then
  echo "  等待超时，本次跳过（下次 cron 再试）" >> "$LOG"
  exit 0
fi

# 磁盘检查：之前踩过 100% 占满导致写入失败
avail=$(df -P "$DIR" | awk 'NR==2 {print $4}')
if [ "$avail" -lt 200000 ]; then
  echo "  磁盘剩余 ${avail}KB 不足 200MB，跳过" >> "$LOG"
  exit 0
fi

# 清缓存，确保抓到最新数据
rm -rf "$DIR/cache"

# 用 nice 降低优先级，避免影响前台交互
nice -n 10 python3 report.py >> "$LOG" 2>&1
rc=$?

if [ "$rc" -ne 0 ]; then
  echo "  report.py 失败（exit $rc），保留旧产物" >> "$LOG"
  exit 1
fi

nice -n 10 python3 build_html.py >> "$LOG" 2>&1 || {
  echo "  build_html.py 失败，保留旧 index.html" >> "$LOG"
  exit 1
}

# 成功才同步到 shared（原子替换，避免用户读到半个文件）
for f in index.html data.json RANKING.md; do
  [ -f "$DIR/$f" ] && cp "$DIR/$f" "$SHARED/$f.new" && mv "$SHARED/$f.new" "$SHARED/$f"
done

echo "$(date '+%F %T') 刷新完成 ✓" >> "$LOG"
# 日志只留最近 500 行，防止无限增长
tail -500 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
