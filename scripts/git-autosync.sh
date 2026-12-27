#!/bin/bash
# Git Auto-Sync automation script
# Runs after the Notes Sync automation (21:30 IST).
# 1. Waits if notes-sync.sh is still running (up to ~50 min)
# 2. Stages everything, commits if there are changes
# 3. Pushes pending commits to GitHub
# 4. Appends a row to brain/docs/logs/git-sync-log.xlsx

set -uo pipefail

VAULT="/Users/sumitbhaya/projects"
LOG_DIR="$VAULT/brain/docs/logs"
PY="$VAULT/.venv/bin/python"
HELPER="$VAULT/scripts/log_git_to_excel.py"

mkdir -p "$LOG_DIR"
cd "$VAULT" || exit 1
"$PY" "$HELPER" --init

NOW_DATE="$(date '+%Y-%m-%d')"
NOW_TIME="$(date '+%H:%M')"

# Wait for the notes-sync automation if it is still running (max ~50 minutes)
for _ in $(seq 1 100); do
  if pgrep -f "scripts/notes-sync.sh" >/dev/null 2>&1; then
    sleep 30
  else
    break
  fi
done

# Stage all changes (ignored files are already excluded by .gitignore)
git add -A

FILES="$(git diff --cached --name-only | wc -l | tr -d ' ')"
ACTION=""
if [ "$FILES" -gt 0 ]; then
  MSG="🤖 Auto-sync: notes + logs $NOW_DATE $NOW_TIME"
  if git commit -m "$MSG" >/dev/null 2>&1; then
    ACTION="💾 Auto commit"
  else
    "$PY" "$HELPER" "$NOW_DATE" "$NOW_TIME" "❌ Commit failed" "main" "—" "$FILES" "❌ Failed"
    exit 1
  fi
fi

# Are there commits to push?
AHEAD="$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)"
if [ "$FILES" -eq 0 ] && [ "$AHEAD" -eq 0 ]; then
  exit 0
fi

if [ -z "$ACTION" ]; then
  ACTION="📤 Push pending"
  FILES="$AHEAD"
fi

COMMIT="$(git rev-parse --short HEAD)"
if git push origin main >> "$LOG_DIR/.git-automation-output.log" 2>&1; then
  "$PY" "$HELPER" "$NOW_DATE" "$NOW_TIME" "$ACTION" "main" "$COMMIT" "$FILES" "✅ Pushed"
else
  "$PY" "$HELPER" "$NOW_DATE" "$NOW_TIME" "$ACTION" "main" "$COMMIT" "$FILES" "❌ Push failed"
  exit 1
fi

exit 0
