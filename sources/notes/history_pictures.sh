#!/usr/bin/env bash
# The generated pictures of the nine history books: one serial Codex queue. It waits until the queue of the career books
# (process $1, if given) has ended or has no grey stub left. Stops on sources/PAUSE or sources/notes/pictures.stop.
# usage: history_pictures.sh [pid of the career queue]    log: sources/notes/history_pictures.log
cd "$(dirname "$0")/../.."
L=sources/notes/history_pictures.log; W=${TMPDIR:-/tmp}/history_pictures_work; mkdir -p "$W"
stop() { [ -e sources/PAUSE ] || [ -e sources/notes/pictures.stop ]; }
career_left() { find ../one-career-book/images/book9/ai ../one-career-book/images/book1[0-4]/ai -name '*.jpg' -size -20k 2>/dev/null | wc -l; }
while [ -n "${1:-}" ] && kill -0 "$1" 2>/dev/null && [ "$(career_left)" -gt 5 ]; do stop && exit 0; sleep 300; done
# pictures that the text no longer uses
SKIP="cwd-wars-vietnam-trail nin-iran-egypt-arab-lands-dredgers"
for b in 1 2 3 4 5 6 7 8; do
  for f in images/book$b/ai/batch_*.txt; do
    for stem in $(grep -E '^[a-z0-9-]+ *\| *[0-9]:[0-9]' "$f" | cut -d'|' -f1 | tr -d ' '); do
      stop && exit 0
      case " $SKIP " in *" $stem "*) continue;; esac
      j=images/book$b/ai/$stem.jpg
      [ -e "$j" ] && [ "$(stat -c %s "$j")" -gt 20000 ] && continue
      awk -v s="$stem" 'BEGIN{RS=""} {split($0,a,"[|\n]"); gsub(/ /,"",a[1]); if(a[1]==s) print}' "$f" > "$W/$stem.txt"
      python3 tools/ai_images.py --book $b "$W/$stem.txt" --work "$W" >> $L 2>&1 < /dev/null   # without /dev/null ffmpeg eats the list
    done
  done
done
echo "$(date '+%F %H:%M') queue ended; stubs left: $(find images -path '*ai*' -name '*.jpg' -size -20k | wc -l)" >> $L
