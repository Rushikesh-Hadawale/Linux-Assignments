#!/usr/bin/env bash
set -uo pipefail
service=${1:-nginx}
log=${REPORT_LOG:-system_report.log}
manager=${SERVICE_MANAGER:-systemctl}
report() {
echo "System report | $(date '+%F %T %Z')"
echo "Logged-in users"; who
echo "System load"; uptime
echo "Disk usage"; df -h || exit 1
df -Pk | awk 'NR>1 {p=$5; sub(/%$/,"",p); if(p+0>80) {print "ALERT:",$1,$5,"full"; found=1}} END {if (!found) print "All partitions at or below 80%"}'
command -v "$manager" >/dev/null || { echo "Service manager unavailable: $manager"; exit 1; }
if "$manager" is-active --quiet "$service"; then
  echo "$service is running"; exit 0
fi
echo "$(date): restarting $service"
"$manager" restart "$service" || { echo "Restart failed"; exit 1; }
for attempt in 1 2 3; do
  if "$manager" is-active --quiet "$service"; then
    echo "$service running after check $attempt"; exit 0
  fi
  sleep 1
done
echo "$service failed verification"; exit 1
}
report 2>&1 | tee -a "$log"
