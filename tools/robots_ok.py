#!/usr/bin/env python3
"""Does a site's robots.txt close a page to Claude's agents, or to every robot?

    python3 tools/robots_ok.py URL [URL ...]
    python3 tools/robots_ok.py --ledger sources/ledger/<slug>.md [...]

One line per URL (one robots.txt request per host): OPEN, CLOSED (agent names) or UNKNOWN (robots.txt refused or
unreachable). A CLOSED page is not read and not cited (run of 2026-12-22). Exit code 1 if any page is CLOSED.
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, unquote, urlsplit

AGENTS = ("ClaudeBot", "Claude-User", "Claude-Web", "Claude-SearchBot", "anthropic-ai", "*")
UA = "fact-check"


class Robots:
    """RFC 9309: the group that names the agent, else "*"; the longest matching rule wins, Allow on a tie; "*" and a
    final "$" are wildcards. (urllib.robotparser ignores wildcards and takes the first match: closed pages of
    magnet.me came out OPEN until 2026-12-23.)"""

    def __init__(self, body):
        self.groups, names, in_rules = {}, [], False
        for line in body.lstrip("\ufeff").splitlines():
            key, sep, val = line.split("#", 1)[0].partition(":")
            key, val = key.strip().lower(), val.strip()
            if not sep:
                continue
            if key == "user-agent":
                if in_rules:
                    names, in_rules = [], False
                names.append(val.lower())
                self.groups.setdefault(val.lower(), [])
            elif key in ("allow", "disallow"):
                in_rules = True
                if val:
                    for n in names:
                        self.groups[n].append((key == "allow", norm(val)))

    def can_fetch(self, agent, url):
        u = urlsplit(url)
        path = norm((u.path or "/") + ("?" + u.query if u.query else ""))
        best = (0, True)
        for allow, pat in self.groups.get(agent.lower(), self.groups.get("*", [])):
            end = pat.endswith("$")
            rx = ".*".join(re.escape(x) for x in pat.rstrip("$").split("*")) + ("$" if end else "")
            if re.match(rx, path, re.S):
                best = max(best, (len(pat), allow))
        return best[1]


def norm(p):
    return quote(unquote(p, errors="replace"), safe="/?=&*$:;,@!'()+~%")


def rules(root):
    r = subprocess.run(["curl", "-sL", "-m", "20", "-A", UA, "-w", "\n%{http_code}", root + "/robots.txt"],
                       capture_output=True)
    body, _, code = r.stdout.decode("utf8", "replace").rpartition("\n")
    if r.returncode or not code.isdigit():
        return None, "unreachable"
    if code == "200" and "<html" not in body[:2000].lower():
        return Robots(body), ""
    if code in ("200", "404", "410"):
        return "none", "no robots.txt"
    return None, "robots.txt answers " + code


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--ledger":
        urls = sorted({u.rstrip(".,;") for f in args[1:]
                       for u in re.findall(r"https?://[^\s|)>]+", open(f, encoding="utf8").read())})
    else:
        urls = args
    closed = 0
    roots = sorted({"%s://%s" % urlsplit(u)[:2] for u in urls})
    with ThreadPoolExecutor(12) as ex:      # one request per host, hosts in parallel
        seen = dict(zip(roots, ex.map(rules, roots)))
    for u in urls:
        s = urlsplit(u)
        root = "%s://%s" % (s.scheme, s.netloc)
        p, why = seen[root]
        if p is None:
            print("UNKNOWN", u, "(%s)" % why)
        elif p == "none":
            print("OPEN   ", u, "(no robots.txt)")
        else:
            bad = [a for a in AGENTS if not p.can_fetch(a, u)]
            closed += bool(bad)
            print("CLOSED " if bad else "OPEN   ", u, "(%s)" % ", ".join(bad) if bad else "")
    sys.exit(1 if closed else 0)


if __name__ == "__main__":
    main()
