#!/usr/bin/env bash
# Every gate of a selection:  bash tools/gates.sh 3B | 3 | 3:27
# (the build log is checked by tools/build_part.sh itself). Exit 1 on any failure.
set -u
cd "$(dirname "$0")/.."
s=${1:?usage: tools/gates.sh 3 | 3B | 3:27}
b=${s:0:1}; fail=0
python3 tools/check_chapters.py "$s" || fail=1
mapfile -t files < <(python3 - "$s" <<'P'
import sys
sys.path.insert(0, "tools")
from chapters import pick
for r in pick(sys.argv[1]):
    print(r["path"]); print(r["sol"])
P
)
python3 tools/check_ledger.py "${files[@]}" || fail=1
python3 tools/commons_image.py --check "$b" || fail=1
ls images/book"$b"/ai/*.png 2>/dev/null && { echo "PNG illustrations: transcode to JPEG"; fail=1; }
n=$(python3 tools/ai_stubs.py --book "$b" --list 2>/dev/null | wc -l)
[ "$n" -gt 0 ] && echo "  note: $n grey placeholder(s) in Book $b still to generate"
[ $fail = 0 ] && echo "  [$s] gates OK" || echo "  [$s] gates FAILED"
exit $fail
