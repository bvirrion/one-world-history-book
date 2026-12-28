#!/usr/bin/env python3
"""Fetch the photographs of sources/photo_queue.txt one after another, patiently (main session only).

    python3 tools/photo_queue.py [seconds between two pictures, default 60]

A line of the queue: 5A | emo-portugal-africa-asia-elmina | File:ElMina AtlasBlaeuvanderHem.jpg
Lines already on disk are skipped, so the script can be stopped and started again. A refusal for its licence or a wrong name
is written to sources/photo_queue.log and not tried again; "keeps refusing" is tried again on the next round, at most five rounds.
"""
import os
import subprocess
import sys
import time

Q, LOG = "sources/photo_queue.txt", "sources/photo_queue.log"
gap = int(sys.argv[1]) if len(sys.argv) > 1 else 60
dead = set()
for rnd in range(5):
    left = 0
    for ln in open(Q, encoding="utf8"):
        c = [x.strip() for x in ln.split("|", 2)]
        if ln.startswith("#") or len(c) != 3:
            continue
        part, stem, name = c
        if (stem, name) in dead or os.path.exists("images/book%s/%s.jpg" % (part[0], stem)):
            continue
        r = subprocess.run([sys.executable, "tools/commons_image.py", "--get", name, part, stem], capture_output=True, text=True)
        busy = "keeps refusing" in r.stderr or "timed out" in r.stderr
        if r.returncode and not busy:
            dead.add((stem, name))
        left += r.returncode != 0 and busy
        msg = "saved" if not r.returncode else (r.stderr.strip().splitlines() or ["failed"])[-1][:200]
        with open(LOG, "a", encoding="utf8") as f:
            f.write("%s %s %s: %s\n" % (time.strftime("%H:%M"), part, stem, msg))
        time.sleep(gap)
    if not left:
        break
