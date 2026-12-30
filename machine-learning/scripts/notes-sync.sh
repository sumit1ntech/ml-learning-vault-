#!/bin/bash
# Notes Sync automation script
# 1. Hashes every notebook under machine-learning/notebooks/
# 2. If nothing changed vs the saved state -> exits quietly (no AI, no tokens)
# 3. If changed -> runs an OpenCode agent to create/merge notes per brain/docs/template.md
# 4. Appends a row per notebook to brain/docs/logs/notes-sync-log.xlsx

set -uo pipefail

VAULT="/Users/sumitbhaya/projects"
REPO="$VAULT/machine-learning"
DOCS="$VAULT/brain/docs"
LOG_DIR="$DOCS/logs"
LOG_XLSX="$LOG_DIR/notes-sync-log.xlsx"
STATE="$LOG_DIR/.notebook-hashes.txt"
PY="$VAULT/.venv/bin/python"
OPENCODE="/Users/sumitbhaya/.opencode/bin/opencode"

mkdir -p "$LOG_DIR"
cd "$REPO" || exit 1
"$PY" "$REPO/scripts/log_to_excel.py" --init

TMP="$(mktemp)"
META="$(mktemp)"
trap 'rm -f "$TMP" "$META"' EXIT

find notebooks -type f -name '*.ipynb' -print0 | sort -z | xargs -0 shasum -a 256 > "$TMP"

# No changes -> quiet exit
if [ -f "$STATE" ] && cmp -s "$TMP" "$STATE"; then
  exit 0
fi

# Build changed-files list (NEW / EDIT / DELETED)
CHANGED=""
if [ -f "$STATE" ]; then
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    path="${line#*  }"
    if ! grep -Fq -- "  $path" "$STATE"; then
      CHANGED+="NEW $path"$'\n'
    elif ! grep -Fqx -- "$line" "$STATE"; then
      CHANGED+="EDIT $path"$'\n'
    fi
  done < "$TMP"
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    path="${line#*  }"
    if ! grep -Fq -- "  $path" "$TMP"; then
      CHANGED+="DELETED $path"$'\n'
    fi
  done < "$STATE"
else
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    CHANGED+="NEW ${line#*  }"$'\n'
  done < "$TMP"
fi

# Collect metadata for logging (decided BEFORE the agent runs)
while IFS= read -r entry; do
  [ -z "$entry" ] && continue
  kind="${entry%% *}"
  path="${entry#* }"
  rel="${path#notebooks/}"
  subject="${rel%%/*}"
  file="${rel#*/}"
  stem="${file%.ipynb}"

  hub="$(find "$DOCS/ml-basics" -maxdepth 1 -type f -iname "${subject}.md" -exec basename {} .md \; 2>/dev/null | head -1)"
  if [ -z "$hub" ]; then
    hub="$(echo "$subject" | awk -F- '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) substr($i,2); OFS="-"; print}')"
  fi

  note_rel="brain/docs/ml-basics/$hub.md"

  if [ "$kind" = "DELETED" ]; then
    action="🗑️ Notebook deleted"
  elif [ -f "$VAULT/$note_rel" ]; then
    action="🔄 Notes merged"
  else
    action="🆕 Note created"
  fi

  printf '%s|%s|%s|%s|%s|%s\n' "$kind" "$path" "$action" "$note_rel" "$hub" "$subject" >> "$META"
done <<< "$CHANGED"

PROMPT="$(cat <<'EOF'
You are the automatic notes-sync agent for the machine-learning vault.

Changed notebooks detected by the Notes Sync automation:
__CHANGED__

Working directories:
- Repo: /Users/sumitbhaya/projects/machine-learning
- Notes root: /Users/sumitbhaya/projects/brain/docs

Do this now:
1. Read /Users/sumitbhaya/projects/brain/docs/template.md and follow it exactly.
2. GRAPH RULE: ONE node per topic total. NEVER create a second hub/note node for a subject (e.g. NO "NumPy Hub") and NEVER create a separate note per notebook/ipynb (e.g. do NOT create numpy-questions.md). The single topic node for numpy is /Users/sumitbhaya/projects/brain/docs/ml-basics/NumPy.md (node name "NumPy"); pandas -> brain/docs/ml-basics/Pandas.md (node name "Pandas"), etc. All study notes, notebook links, and the sync ledger live in that ONE node.
   For each NEW/EDIT notebook (paths are relative to the repo, e.g. notebooks/numpy/questions.ipynb):
   - subject = its folder name (numpy, pandas, ...), stem = filename without .ipynb.
   - Topic node = /Users/sumitbhaya/projects/brain/docs/ml-basics/<Subject>.md (capitalized subject name: NumPy.md for ALL numpy notebooks, Pandas.md for pandas, Matplotlib.md, Seaborn.md, Scikit-learn.md). Title/frontmatter title "<Subject>" (e.g. "NumPy", "Pandas").
   - If the topic node does not exist: create it from the template (frontmatter title "<Subject>", type topic, source notebooks quote, 📓 Notebooks table with direct wikilinks, TOC, sections with verbatim python code blocks + text outputs + tables/callouts, Connections to [[Machine Learning Basics]] + template + notebooks, Sync Info with ledger covering all notebooks). Create the file if missing.
   - If the topic node exists: merge ONLY new cells vs its sync ledger / synced cells list, per the template merge rules. Even if the cells come from a different notebook of the same subject (e.g. questions.ipynb -> brain/docs/ml-basics/NumPy.md), merge them into that SAME node as a new section before Connections. Update TOC, 📓 Notebooks table (add direct [[<name>.ipynb]] link if new), Notebooks covered, synced cells, Last updated date, and ledger (Notebooks line).
   - Keep the graph connected: the single topic node links [[Machine Learning Basics]], and has a 📓 Notebooks section with a DIRECT wikilink to every notebook file of the subject, e.g. [[basics.ipynb]], [[questions.ipynb]]. Add a link for the changed notebook there if missing. Do NOT create any other node. If the subject is new, create the topic node, add its row to /Users/sumitbhaya/projects/brain/docs/Machine Learning Basics.md, and ensure notebooks/<subject>/ folder exists.
   - For DELETED notebooks: do not delete notes; just mention it in your summary.
3. Do NOT modify anything inside /Users/sumitbhaya/projects/brain/docs/logs/ (the automation script writes the Excel log itself).
4. Do NOT edit template.md. Finish with a short summary of files changed.
EOF
)"
PROMPT="${PROMPT/__CHANGED__/$CHANGED}"

NOW_DATE="$(date '+%Y-%m-%d')"
NOW_TIME="$(date '+%H:%M')"

"$OPENCODE" run --agent general --auto --title "Notes Sync $NOW_DATE $NOW_TIME" "$PROMPT"
STATUS=$?

# Write Excel log rows (success or failure)
while IFS='|' read -r kind path action note_rel hub subject; do
  [ -z "${kind:-}" ] && continue
  cells="$(cd "$REPO" && "$PY" -c 'import json,sys; print(len(json.load(open(sys.argv[1])).get("cells", [])))' "$path" 2>/dev/null || echo 0)"
  if [ "$kind" = "DELETED" ]; then
    node="—"
    row_status="⚠️ Kept notes"
  else
    note_base="${note_rel##*/}"; note_base="${note_base%.md}"
    node="[[${note_base}]] linked from [[Machine Learning Basics]]"
    if [ $STATUS -eq 0 ]; then
      row_status="✅ Success"
    else
      row_status="❌ Failed (opencode exit $STATUS)"
    fi
  fi
  "$PY" "$REPO/scripts/log_to_excel.py" "$NOW_DATE" "$NOW_TIME" "$action" "$path" "$note_rel" "$cells" "$node" "$row_status"
done < "$META"

if [ $STATUS -eq 0 ]; then
  cp "$TMP" "$STATE"
fi

exit $STATUS
