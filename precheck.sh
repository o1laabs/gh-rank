#!/bin/sh
# GitHub 热榜刷新的「前置自检」—— 由 minis-scheduled 任务的 --command 首步调用。
#
# 为什么需要它:
#   整轮刷新 35~80 分钟，而它最后才跑到宽口径扫描；那一层被网络打断，
#   前面全白跑（10/27、10/28 20:00 都这样）。所以在起跑前先花 5 次请求
#   确认 5 个宽口径层现在都能连通 —— 连不上就别起跑，等下一轮。
#
#   注意：这里**只探可达性**，不判数据完整性（那是 report.py 的职责）。
#
# 2026-12-18：锁改成 PID 文件（见 refresh.sh 顶部说明）。shared 开了删除保护，
# 本脚本不做任何删除；判活看锁里的 PID 是否还在 /proc 里。
set -u
DIR=$(cd "$(dirname "$0")" && pwd)
cd "$DIR" || exit 1

sh "$DIR/keep-crond.sh"

if [ -f "$DIR/.refresh.lock" ]; then
  pid=$(tr -dc '0-9' < "$DIR/.refresh.lock" 2>/dev/null)
  if [ -n "$pid" ] && [ -d "/proc/$pid" ]; then
    echo "STATE=running"
    echo "上一次刷新仍在进行（pid $pid），本次不重复起跑。"
    echo "日志尾："
    tail -3 "$DIR/refresh.log"
    exit 0
  fi
fi

probe=$(nice -n 10 timeout 240 python3 broad_probe.py 2>&1)
echo "$probe"
case "$probe" in
  *"STATE=BAD"*)
    echo "STATE=probe_bad"
    echo "宽口径层当前不可达，本次不起跑（避免白跑一小时）。等下一轮。"
    exit 0
    ;;
esac

if pgrep -f whisper-cli > /dev/null 2>&1; then
  echo "STATE=busy_whisper"
  echo "whisper-cli 占用 CPU，本次跳过（refresh.sh 自己也会等，但别在这上面耗时间）。"
  exit 0
fi

nohup setsid sh -c 'sh "$1"/refresh.sh >/dev/null 2>&1; echo EXIT=$? > /tmp/ghrank_exit' _ "$DIR" \
  > /dev/null 2>&1 &
# 起跑确认：等 8 秒看锁里是不是换成了活着的 PID。没拿到就是没起来，必须说出来，
# 不能让调用方以为 "STATE=started" 就等于在跑（2026-10-30 踩过）。
sleep 8
pid=$(tr -dc '0-9' < "$DIR/.refresh.lock" 2>/dev/null)
if [ -n "$pid" ] && [ -d "/proc/$pid" ]; then
  echo "STATE=started"
  echo "刷新已在后台起跑（pid $pid），约需 35~80 分钟。"
else
  echo "STATE=start_failed"
  echo "后台进程没拿到锁，刷新未起跑。日志尾："
  tail -5 "$DIR/refresh.log"
fi
