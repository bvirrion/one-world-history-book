#!/usr/bin/env python3
r"""thousands.py [--write] <file.tex>...: comma thousands (10,000; 4,500) become \num{10000}, \num{4500}, as in the other One Course books.
Comments, \num/\qty arguments, URLs, coordinates "(8,500)" of drawings and pgf options are left alone; what is skipped in a drawing is listed."""
import re, sys
PAT = re.compile(r'(?<![\d.,{(\w])(?<!\{,\})(\d{1,3}(?:(?:,|\{,\})\d{3})+)(?![\d,]*\d)(?!\{,\})')
def convert(path, write):
    out, n, skipped, draw = [], 0, [], False
    for k, line in enumerate(open(path), 1):
        if re.search(r'\\begin\{(tikzpicture|axis|groupplot)\}', line): draw = True
        m = re.search(r'(?<!\\)%', line)
        body, tail = (line[:m.start()], line[m.start():]) if m else (line, '')
        if re.search(r'\\(url|href|includegraphics|label|cref|ref)\{[^}]*\d,\d{3}', body): skipped.append((k, line.strip()[:110])); out.append(line); continue
        if draw and not re.search(r'node|label|caption|legend', body):
            if PAT.search(body): skipped.append((k, line.strip()[:110]))
        else:
            def sub(m):
                nonlocal n
                n += 1
                return r'\num{' + m.group(1).replace('{,}', '').replace(',', '') + '}'
            if re.search(r'axis cs:|coordinates|\bat\s*\(|tick(?:labels|\s*label)?s?\s*=|foreach', body):
                if PAT.search(body): skipped.append((k, line.strip()[:110]))
            else: body = PAT.sub(sub, body)
        if re.search(r'\\end\{(tikzpicture)\}', line): draw = False
        out.append(body + tail)
    if write and n: open(path, 'w').write(''.join(out))
    print(f"{path}: {n}" + (' written' if write and n else ''))
    for k, s in skipped: print(f"   skipped l. {k}: {s}")
    return n
if __name__ == '__main__':
    w = '--write' in sys.argv; fs = [a for a in sys.argv[1:] if a != '--write']
    print('total', sum(convert(f, w) for f in fs))
