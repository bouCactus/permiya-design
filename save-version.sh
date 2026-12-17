#!/bin/bash
# Save a new version of the Permiya design and push it to GitHub.
# Usage:  ./save-version.sh "what changed"
set -e
cd "$(dirname "$0")"
MSG="${1:-design update}"
if [ -z "$(git status --porcelain)" ]; then echo "Nothing changed since the last version."; exit 0; fi
LAST=$(git tag --list 'v*' --sort=-v:refname | head -1); LAST=${LAST:-v1.0}
MAJOR=$(echo "${LAST#v}" | cut -d. -f1); MINOR=$(echo "${LAST#v}" | cut -d. -f2)
NEXT="v$MAJOR.$((MINOR+1))"
CHANGED=$(git status --porcelain design/ | awk '{print $2}' | sed 's#design/##; s#\.dc\.html##; s#\.json##' | paste -sd ', ' -)
printf '\n## %s – %s\n- %s\n- Files: %s\n' "$NEXT" "$(date +%Y-%m-%d)" "$MSG" "${CHANGED:-none in design/}" >> CHANGELOG.md
git add -A
git commit -m "$NEXT – $MSG" -m "Changed: ${CHANGED:-none in design/}"
git tag -a "$NEXT" -m "$MSG"
git push origin HEAD --follow-tags
echo "Saved and pushed $NEXT"
