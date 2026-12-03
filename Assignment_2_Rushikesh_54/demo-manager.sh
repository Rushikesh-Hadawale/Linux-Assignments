#!/usr/bin/env bash
# Adapter for the assignment's disposable HTTP service on macOS.
set -eu
url=http://127.0.0.1:19542/
case "$1" in
  is-active) curl -fsS --max-time 1 "$url" >/dev/null 2>&1 ;;
  restart) python3 -m http.server 19542 --bind 127.0.0.1 --directory demo-site >service.log 2>&1 & echo $! >service.pid ;;
  *) exit 2 ;;
esac
