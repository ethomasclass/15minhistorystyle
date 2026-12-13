"""Reading-time QA of a cut: for every 2D piece, does its picture stay until each text item has had its reading time?
  python -X utf8 read_qa4.py v2     reads the render logs (build/logs/*.txt: "shown .. leaves .. needs ..") and the shots csv"""
import csv, glob, os, re, sys
V = sys.argv[1]
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
need = {}
for f in sorted(glob.glob(H + '/build/**/*.txt', recursive=True) + glob.glob(H + '/build/**/*.log', recursive=True), key=os.path.getmtime):
    cur = []
    for l in open(f, encoding='utf-8', errors='replace'):
        m = re.search(r"'(.+)'\s+shown\s+([\d.]+)\s+leaves\s+([\d.]+).*needs\s+([\d.]+)", l)
        if m:
            cur.append((m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))))
            continue
        m = re.match(r'(?:ok )?((?:ex|desk|badges|term|decl)_\w+)', l)
        if m and cur:
            need[m.group(1)] = cur
            cur = []
R = list(csv.DictReader(open(f'C:/15minhistory_renders/ep4/previews/cut/ep4_roughcut_{V}_shots.csv', encoding='utf-8-sig')))
end = {}
for r in R:
    n = os.path.splitext(os.path.basename(r['source']))[0]
    if r['kind'] == '2D':
        a, L = float(r['src_in_s']), float(r['length_s'])
        e = end.setdefault(n, [a, a + L, r['out_in']])
        e[1] = max(e[1], a + L)
print('pieces with reading data', sorted(set(need) & set(end)).__len__(), 'of', len(end))
for n, (a, b, o) in end.items():
    if n not in need:
        print('  no data', n); continue
    for t, s, lv, nd in need[n]:
        on = min(b, lv) - max(a, s)
        if on < min(nd, lv - s) - 0.12:
            print(f'SHORT {o} {n}: "{t[:50]}" on {on:.2f} s, needs {nd:.2f} (short {min(nd, lv - s) - on:.2f}); in {a:.2f} out {b:.2f}')
