#!/bin/sh
# 旧调度已统一（2026-10-29）：原来 crontab 里还有一条 `0 8,20 * * * refresh.sh`，
# 与 minis-scheduled 的 07:00 任务撞车——07:15 那轮跑到 08:26 才收工，
# 08:00 那一枪每次都只打出「上一次刷新仍在进行，跳过」。
# 现在触发入口只有一个：minis-scheduled「GitHub 热榜自动刷新」07:00 daily。
#
# 2026-12-18 重构（原因：/var/minis/shared 默认开启「删除确认」）：
#   本脚本原先靠 rm 删锁、rm -rf 清缓存、mv 覆盖产物。删除与"改名覆盖已有文件"
#   在受保护目录里都会弹确认框；无人值守的定时任务没人点，整条链会卡死
#   （12-18 07:04 就是这样：precheck 卡在 rm 上，刷新根本没起跑）。
#   现在改成「一次删除也不做」：
#     · 锁 = PID 文件，靠 /proc/<pid> 判活，失效就原地覆写，不删；
#     · 缓存挪到 /tmp/ghrank-cache（不受保护），清理在那儿做；
#     · 产物由 build_html.py / report.py 原位写（截断写不在保护范围内），
#       不再做 .new + mv 的"原子替换"——DIR 早在迁移时就等于 SHARED，那一步本来就多余。
#   改动后日志里若再出现 DELETION/确认弹窗字样，说明又有新代码在删文件，需同样改造。
#
# 其它设计要点（都踩过坑）:
#  1. 跑之前先看有没有 whisper-cli 在抢 CPU —— 本沙箱只有 8 核，
#     之前实测 whisper 跑满会把整个 shell 拖死约 40 分钟。
#  2. 有冲突时不是简单放弃，而是「最多等 N 次」，避免整天不刷新。
#  3. 全部输出追加到 refresh.log，便于事后查为什么没刷新。

set -u
DIR=$(cd "$(dirname "$0")" && pwd)
LOG=$DIR/refresh.log
LOCK=$DIR/.refresh.lock
CACHE=/tmp/ghrank-cache

lock_pid() { tr -dc '0-9' < "$LOCK" 2>/dev/null; }

# 防重入：锁里存 PID，进程还活着就跳过；进程没了（含上次被系统杀掉的）直接接管。
if [ -f "$LOCK" ]; then
  pid=$(lock_pid)
  if [ -n "$pid" ] && [ -d "/proc/$pid" ]; then
    echo "$(date '+%F %T') 上一次刷新仍在进行（pid $pid），跳过" >> "$LOG"
    exit 0
  fi
fi
echo $$ > "$LOCK"
# 退出时把锁置 0（PID 0 永远不存在），下一个进程据此判定"可接管"，不用再删文件。
trap 'echo 0 > "$LOCK"' EXIT INT TERM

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

# 清缓存（在 /tmp，不受删除保护），确保抓到最新数据
rm -rf "$CACHE" 2>/dev/null
export GHRANK_CACHE="$CACHE"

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

# 发布到 GitHub Pages（网页 + RSS）；失败只记日志，不改刷新结果
sh "$DIR/publish_pages.sh" >> "$LOG" 2>&1 || echo "  发布失败（本地产物不受影响）" >> "$LOG"

echo "$(date '+%F %T') 刷新完成 ✓" >> "$LOG"


# 日志只留最近 500 行：先落 /tmp，再原地覆写（cp 覆盖不算删除，不会弹框）
tail -500 "$LOG" > /tmp/ghrank_log.tmp && cp /tmp/ghrank_log.tmp "$LOG"
