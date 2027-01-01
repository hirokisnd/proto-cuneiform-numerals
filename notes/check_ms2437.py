"""Count the numbered entries of MS 2437 (P006054) and compare them with its closing total. Argument: uruk-iii.txt"""
import re, sys
V = {'N01': 1, 'N14': 10, 'N34': 60}
on, col, items, first, women, total = False, '', {}, 0, 0, None
for l in open(sys.argv[1], encoding='utf-8'):
    l = l.strip()
    if l.startswith('&P'): on = l.startswith('&P006054')
    if not on: continue
    if l.startswith('@'): face = l if not l.startswith('@column') else face; col = l
    m = re.match(r'(\d+)\.(?:([ab])\.)? (.*)', l)
    if not m: continue
    q, _, signs = m[3].partition(','); n = sum(int(a) * V[b] for a, b in re.findall(r'(\d+)\((N\d+)\)', q))
    if signs.strip() == 'SAG': total = n; continue
    items.setdefault((face, col), set()).add(m[1])
    if m[2] == 'b': women += n
    else: first += n
k = [len(x) for x in items.values()]
print('entries per column', k, '=', sum(k), '| closing SAG total', total, '| sum of first numbers', first, '| sum of SAL', women)
assert sum(k) == total == 62
