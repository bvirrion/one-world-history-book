#!/usr/bin/env python3
"""Fetch one web page or PDF for fact-checking, only if the site's robots.txt lets us.

    python3 tools/fetch.py URL OUTPUT-FILE

The check and the fetch are one step, so that a closed page is never requested. Every redirect is checked in the same way
before it is followed. CLOSED: nothing is fetched. UNKNOWN (robots.txt refused or unreachable): fetched, and kept only if the
site serves the page normally. Hosts that refused us before (the two lists of the run file) are not asked again.
At most one request every two seconds to a host, for all writers together. Exit code 0 only if the page was saved.
"""
import fcntl
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import robots_ok

ROOT = Path(__file__).resolve().parent.parent
UA = "textbook-fact-check/1.0"
LIMIT = 80 * 1024 * 1024


def refused_hosts():
    """Hosts named in the lists "refused us" and "closed to us" of the run file."""
    out, on = set(), False
    for line in (ROOT / "sources/BATCH_BOOKS_1-9.md").read_text(encoding="utf8").splitlines():
        if line.startswith("- "):
            on = line.startswith(("- **refused us", "- **closed to us", "- **never used"))
        elif not line.startswith("  "):
            on = False
        if on:
            out |= set(re.findall(r"(?<![\w.@/-])(?:[a-z0-9-]+\.)+[a-z]{2,}(?![\w/]| item pages| search)", re.sub(r"\([^)]*\)", "", line)))
    return out


def host_of(url):
    return (urlsplit(url).hostname or "").lower()


def listed(url, hosts):
    h = host_of(url)
    return next((x for x in hosts if h == x or h.endswith("." + x)), None)


def allowed(url):
    s = urlsplit(url)
    rules, why = robots_ok.rules("%s://%s" % (s.scheme, s.netloc))
    if rules is None:
        return "UNKNOWN", why
    if rules == "none":
        return "OPEN", why
    bad = [a for a in robots_ok.AGENTS if not rules.can_fetch(a, url)]
    return ("CLOSED", ", ".join(bad)) if bad else ("OPEN", "")


def wait_turn(host):
    d = ROOT / "build" / "fetch-turns"
    d.mkdir(parents=True, exist_ok=True)
    with open(d / re.sub(r"[^a-z0-9.-]", "_", host), "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        last = float(f.read() or 0)
        time.sleep(min(2.0, max(0.0, last + 2 - time.time())))
        f.truncate(0)
        f.write(str(time.time()))


def get(url, out):
    r = subprocess.run(["curl", "-sS", "-m", "90", "--proto", "=http,https", "--max-filesize", str(LIMIT), "-A", UA,
                        "-o", str(out), "-w", "%{http_code} %{redirect_url}", "--", url], capture_output=True, text=True)
    code, _, to = r.stdout.partition(" ")
    return code, to.strip(), r.stderr.strip()


def main():
    if len(sys.argv) != 3 or not sys.argv[1].startswith(("http://", "https://")):
        sys.exit(__doc__)
    url, out = sys.argv[1], Path(sys.argv[2])
    if out.exists():
        sys.exit("NOT FETCHED: %s exists" % out)
    hosts, part = refused_hosts(), out.with_name(out.name + ".part")
    for _ in range(6):
        x = listed(url, hosts)
        if x:
            sys.exit("NOT FETCHED: %s is on the run file's list of hosts that refuse us: use another source" % x)
        state, why = allowed(url)
        if state == "CLOSED":
            sys.exit("NOT FETCHED: robots.txt closes %s (%s): neither read nor cited" % (url, why))
        wait_turn(host_of(url))
        code, to, err = get(url, part)
        if code.startswith("3") and to:
            url = urljoin(url, to)
            continue
        if code != "200":
            part.unlink(missing_ok=True)
            sys.exit("NOT FETCHED: %s answers %s %s; do not ask again" % (url, code, err))
        part.rename(out)
        print("SAVED %s, %d bytes, from %s%s" % (out, out.stat().st_size, url, "" if state == "OPEN" else
              " (robots.txt unknown: use it only if it is the normal page, not a robot check)"))
        return
    part.unlink(missing_ok=True)
    sys.exit("NOT FETCHED: too many redirects")


if __name__ == "__main__":
    main()
