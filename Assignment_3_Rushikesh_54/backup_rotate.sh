#!/usr/bin/env bash
set -eu
src=${1:?Usage: backup_rotate.sh SOURCE BACKUP_DIRECTORY}
dest=${2:?Supply the backup directory}
tmp=
finish() {
  status=$?
  [ -z "$tmp" ] || rm -f "$tmp"
  result=SUCCESS; [ "$status" -eq 0 ] || result=FAILED
  message="$(date '+%F %T %Z') $result backup of $src (exit $status)"
  echo "$message"
  if [ -n "${MAIL_TO:-}" ]; then
    printf '%s\n' "$message" | mail -s "Backup $result" "$MAIL_TO" || echo "Mail delivery command failed" >&2
  fi
}
trap finish EXIT
source_path=$(cd "$src" && pwd -P)
src=$source_path
mkdir -p "$dest"
dest=$(cd "$dest" && pwd -P)
case "$dest/" in "$src/"*) echo "Choose a destination outside the source" >&2; exit 2;; esac
archive="$dest/backup_$(date +%F).tar.gz"
tmp=$(mktemp "$dest/.archive.XXXXXX")
tar -czf "$tmp" -C "$(dirname "$src")" "$(basename "$src")"
tar -tzf "$tmp" >/dev/null
mv "$tmp" "$archive"; tmp=
echo "Created $(basename "$archive")"
# ISO dates sort chronologically in the C locale.
export LC_ALL=C
shopt -s nullglob
files=("$dest"/backup_[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].tar.gz)
for ((i=0; i<${#files[@]}-5; i++)); do
  echo "Removing $(basename "${files[i]}")"; rm -- "${files[i]}"
done
