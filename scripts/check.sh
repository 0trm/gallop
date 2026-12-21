#!/usr/bin/env bash
# Every check main must pass, in one command:  bash scripts/check.sh
#
# Runs from a fresh clone on Ubuntu or macOS with no secrets. Its one network
# use is installing requirements.txt into .venv when markdown-it is missing.
# Every check runs even after one fails; the summary lists each failure and
# the script exits 1 if there is any. The Stop hook (.claude/hooks/on-stop.sh)
# and CI (.github/workflows/pages.yml) run this same file.

set -u
cd "$(dirname "$0")/.." || { echo "check.sh: cannot reach the repository root" >&2; exit 1; }

tmp=$(mktemp -d "${TMPDIR:-/tmp}/gallop-check.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT
failed=()
details=()

# run <name> <command...>: one check, its output shown, a failure recorded with
# the lines that say what failed.
run() {
  local name=$1; shift
  echo "== $name"
  "$@" > "$tmp/out" 2>&1
  local status=$?
  cat "$tmp/out"
  if [ "$status" -eq 0 ]; then
    echo "ok: $name"
  else
    echo "FAIL: $name"
    failed+=("$name")
    details+=("$(grep -E '^(FAIL |build|  site/|  README)' "$tmp/out" | head -12)")
  fi
  echo
}

# The site build needs markdown-it-py at the pinned version.
PY=python3
[ -x .venv/bin/python ] && PY=.venv/bin/python
if ! "$PY" -c 'import markdown_it' 2>/dev/null; then
  echo "== setup: markdown-it is missing, installing requirements.txt into .venv"
  if python3 -m venv .venv && .venv/bin/python -m pip install --quiet \
      --disable-pip-version-check -r requirements.txt; then
    PY=.venv/bin/python
  else
    echo "setup failed: the checks that need markdown-it will fail"
  fi
  echo
fi

# claude plugin validate needs no login. CI installs Claude Code to run it.
validate() {
  local status=0
  claude plugin validate . --json > "$tmp/validate.json" 2> "$tmp/validate.err" || status=1
  "$PY" scripts/lint.py --plugin-report "$tmp/validate.json" || status=1
  if [ "$status" -ne 0 ]; then
    cat "$tmp/validate.err"
    claude plugin validate . 2>&1 | tail -40
  fi
  return "$status"
}

run "site build is current" "$PY" site/build.py --check
run "repository lint" "$PY" scripts/lint.py
if command -v claude > /dev/null 2>&1; then
  run "plugin validates and ships only the skills" validate
else
  echo "== plugin validates and ships only the skills"
  echo "skipped: claude is not on PATH"
  echo
fi

echo "== summary"
if [ "${#failed[@]}" -eq 0 ]; then
  echo "check.sh: every check passed"
  exit 0
fi
echo "check.sh: ${#failed[@]} check(s) failed"
for i in "${!failed[@]}"; do
  echo "- ${failed[$i]}"
  [ -n "${details[$i]}" ] && printf '%s\n' "${details[$i]}" | sed 's/^/    /'
done
echo "check.sh: fix the failures above and run it again"
exit 1
