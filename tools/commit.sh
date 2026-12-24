#!/bin/bash
# bash tools/commit.sh "message"   add, check, commit, push; retries because builders change files while git reads them
cd "$(dirname "$0")/.."; ok=0
for i in 1 2 3 4; do if git -c core.safecrlf=false add -A 2>/tmp/ga.txt; then ok=1; break; fi; sleep 1; done
[ $ok = 1 ] || { echo "ADD FAILED:"; grep -v "LF will be" /tmp/ga.txt | head -3; exit 1; }
bad=$(git diff --cached --name-only | grep -E "^references/|modern_ref/.*\.(jpg|png)|^research/raw/" | head -3); [ -z "$bad" ] || { echo "REFUSED, private or copyrighted: $bad"; git reset -q; exit 1; }
big=$(git diff --cached --name-only --diff-filter=AM | while read -r f; do s=$(stat -c %s "$f" 2>/dev/null || echo 0); [ "$s" -gt 40000000 ] && echo "$f $s"; done); [ -z "$big" ] || { echo "REFUSED, too big: $big"; git reset -q; exit 1; }
git diff --cached --quiet && { echo "nothing to commit"; exit 0; }
git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" && git push -q && git log --format='committed and pushed: %h %s' -1
