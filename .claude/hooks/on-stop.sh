#!/usr/bin/env bash
# Stop hook: before Claude finishes a turn in this repo, run scripts/check.sh.
#
#   exit 0  the checks pass, and Claude may stop
#   exit 2  the checks fail: Claude reads the failures on stderr and keeps working
#
# The third failure in a row in one session ends the loop: the hook prints a
# systemMessage for the person and exits 0, so a failure Claude cannot fix
# never traps the session. It never exits 1, which Claude Code reads as a broken
# hook and lets Claude stop without the failures. Wired in .claude/settings.json;
# check.sh runs only this repository's own code.

input=$(cat)
session=$(printf '%s' "$input" | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n 1)
session=$(printf '%s' "${session:-unknown}" | tr -cd 'A-Za-z0-9_-')
count_file="${TMPDIR:-/tmp}/gallop-on-stop-${session}"

cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" 2>/dev/null || {
  echo "on-stop: cannot reach the project directory; skipping the checks"
  exit 0
}
if [ ! -f scripts/check.sh ]; then
  echo "on-stop: this checkout has no scripts/check.sh; nothing to run"
  exit 0
fi

output=$(bash scripts/check.sh 2>&1)
if [ $? -eq 0 ]; then
  rm -f "$count_file"
  echo "on-stop: scripts/check.sh passed"
  exit 0
fi

tries=$(cat "$count_file" 2>/dev/null)
case "$tries" in '' | *[!0-9]*) tries=0 ;; esac
tries=$((tries + 1))
if [ "$tries" -ge 3 ]; then
  rm -f "$count_file"
  printf '{"systemMessage": "gallop checks still fail after 3 tries in a row. Run bash scripts/check.sh and fix what it lists before this merges."}\n'
  exit 0
fi
echo "$tries" > "$count_file"
{
  printf '%s\n\n' "$output"
  echo "scripts/check.sh failed (try $tries of 3). Fix what it lists, then finish."
} >&2
echo "on-stop: scripts/check.sh failed, try $tries of 3"
exit 2
