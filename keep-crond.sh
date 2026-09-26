#!/bin/sh
# crond 守护：确保 crond 一直活着。
#
# 为什么需要它:
#   crond 本身实测能正常触发任务（每分钟测试连触发 3 次），
#   但它和其他后台进程一样，app 一进后台/被系统回收就会死。
#   所以光装 crontab 不够，必须有个"把 crond 拉起来"的机制。
#
# 谁来看守这个看守者？—— 由 minis-scheduled（app 原生闹钟）负责定时唤醒，
# 那才是唯一能在 app 挂起时依然触发的东西。

set -u
LOG=/var/minis/workspace/gh-rank/crond.log

if pgrep -x crond > /dev/null 2>&1; then
  exit 0
fi

crond -b -l 8 2>> "$LOG"
sleep 1
if pgrep -x crond > /dev/null 2>&1; then
  echo "$(date '+%F %T') crond 已拉起 (pid $(pgrep -x crond | head -1))" >> "$LOG"
else
  echo "$(date '+%F %T') crond 拉起失败" >> "$LOG"
fi
tail -200 "$LOG" > "$LOG.tmp" 2>/dev/null && mv "$LOG.tmp" "$LOG" 2>/dev/null
