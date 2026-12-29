#!/usr/bin/env bash
# Create the GitHub Projects (v2) board for this repo and add every issue to it.
#
# One-time prerequisite (adds the "project" scope to your gh token; opens a browser):
#   gh auth refresh -s project,read:project
#
# Usage:
#   bash scripts/setup_github_project.sh [owner/repo]
set -euo pipefail

REPO="${1:-SaeedSheikhAmiri/amazon-zero-capital-agent}"
OWNER="${REPO%%/*}"
TITLE="Amazon Zero-Capital — \$8k/week"

if ! gh project list --owner "$OWNER" >/dev/null 2>&1; then
  echo "ERROR: gh token is missing the 'project' scope." >&2
  echo "Run this once, approve in the browser, then rerun this script:" >&2
  echo "  gh auth refresh -s project,read:project" >&2
  exit 1
fi

URL=$(gh project create --owner "$OWNER" --title "$TITLE")
NUM=$(echo "$URL" | grep -oE '[0-9]+$')
echo "Created project #$NUM: $URL"

gh project link "$NUM" --owner "$OWNER" --repo "$REPO" >/dev/null 2>&1 || true

count=0
while IFS= read -r issue_url; do
  [ -z "$issue_url" ] && continue
  gh project item-add "$NUM" --owner "$OWNER" --url "$issue_url" >/dev/null && count=$((count + 1))
done < <(gh issue list --repo "$REPO" --state all --limit 100 --json url --jq '.[].url')

echo "Added $count issues to the board: $URL"
