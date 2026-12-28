#!/usr/bin/env bash
# Builds (TeX Live 2026, at most six at a time on the machine, low priority, 3 GB each):
#   tools/build_part.sh 3              the whole book     -> build/one_world_history_book_3_ancient.pdf
#   tools/build_part.sh 3B             third B of Book 3  -> build/3B/one_world_history_book_3_B.pdf
#   tools/build_part.sh 3 27           chapter 27 alone   -> build/3-27/one_world_history_book_3_27.pdf
# The chapter number is its number in the BOOK (column k of sources/chapters.csv). A third or a chapter keeps its real
# chapter numbers. References to chapters of the same book that are not in the build print ??, and are counted apart:
# "undefined (elsewhere)" is fine, "undefined (missing)" is an error. Prints one summary line, then what is wrong.
set -u
cd "$(dirname "$0")/.."
export PATH="$HOME/texlive/2026/bin/x86_64-linux:$PATH"
h=${1:?usage: tools/build_part.sh 3 | 3B | 3 27}; k=${2:-}
n=${h//[ABC]/}; t=${h//[0-9]/}
entry=$(ls one_world_history_book_"${n}"_*.tex | head -1)
if [ -z "$t$k" ]; then out=build; src=$entry
else
  id=${t}${k}; [ -n "$k" ] && out=build/$n-$k || out=build/$h
  mkdir -p "$out"; src=$out/one_world_history_book_${n}_${id}.tex
  python3 tools/part_entry.py "$n" "$t" "$k" "$entry" > "$src.new" || exit 2
  cmp -s "$src.new" "$src" && unlink "$src.new" || mv "$src.new" "$src"
fi
slots=/tmp/claude-1000/history-build-slots; mkdir -p "$slots" "$out"
while :; do
  for i in 1 2 3 4 5 6; do exec 9>"$slots/$i"; if flock -n 9; then break 2; fi; done
  sleep 2
done
exec 8>"$out/.lock-$(basename "$src" .tex)"; flock 8
t0=$SECONDS
systemd-run --user --scope -q -p MemoryMax=3G nice -n 19 latexmk -interaction=nonstopmode -outdir="$out" "$src" > "$out/$(basename "$src" .tex).latexmk" 2>&1
rc=$?
python3 tools/log_check.py "$out/$(basename "$src" .tex).log" "$n"; lc=$?
echo "  $h ${k:-}: latexmk exit $rc, $((SECONDS - t0)) s -> $out/$(basename "$src" .tex).pdf"
[ $rc = 0 ] && [ $lc = 0 ]
