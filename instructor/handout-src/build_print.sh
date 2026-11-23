#!/usr/bin/env bash
# Combine the printed handouts into two print jobs, written to instructor/print/:
#   group_print.pdf        one copy per table: everything the groups get, both days
#   participant_print.pdf  one copy per person: overview, vocabulary sheet, MLOps canvas
# Every document starts on a new sheet: one with an odd page count gets a blank page.
# Print both double-sided, A4, "flip on long edge" (all pages are portrait).
# Not included: the Module 3 monitoring canvas (A3, print separately) and the
# optional take-home worksheet (spares only).
# Rebuild the source PDFs first if you edited them, then run from the repo root:
#   bash instructor/handout-src/build_print.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
out=instructor/print
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$out"

# Pad to an even page count so the next document starts on a new sheet.
even() {
  local src=$1 dst=$2 n
  n=$(pdfinfo "$src" | awk '/^Pages:/ {print $2}')
  if (( n % 2 )); then pdfjam --quiet "$src" "1-$n,{}" -o "$dst"; else cp "$src" "$dst"; fi
}

# The discussion card and the canvas are A4 landscape: turn them onto portrait A4 so one duplex setting works.
pdfjam --quiet --paper a4paper --angle 90 1-introduction/discussion-card.pdf -o "$tmp/discussion-card.pdf"
pdfjam --quiet --paper a4paper --angle 90 handouts/mlops-canvas.pdf -o "$tmp/mlops-canvas.pdf"

group=("$tmp/discussion-card.pdf" 1-introduction/failure-mode-cards.pdf 3-monitoring/scenario-cards.pdf)
participant=(handouts/overview.pdf handouts/vocabulary.pdf "$tmp/mlops-canvas.pdf")

build() {
  local name=$1; shift
  local parts=() i=0
  for f in "$@"; do even "$f" "$tmp/$name-$i.pdf"; parts+=("$tmp/$name-$i.pdf"); i=$((i + 1)); done
  pdfunite "${parts[@]}" "$out/$name.pdf"
  echo "wrote $out/$name.pdf ($(pdfinfo "$out/$name.pdf" | awk '/^Pages:/ {print $2}') pages)"
}

build group_print "${group[@]}"
build participant_print "${participant[@]}"
