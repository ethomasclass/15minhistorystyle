"""The owner-A contact sheet: one still (the review frame nearest the end) per rendered map/diagram piece
-> C:/15minhistory_renders/ep4/renders/2d/maps_contact.jpg.   python -X utf8 maps_contact4.py"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style4 import contact_sheet, OUT_2D
paths, labels = [], []
for kind in ('map', 'diagram'):
    stills = sorted(glob.glob(f'{OUT_2D}/{kind}/stills/*.png'))
    by = {}
    for p in stills:
        m = re.match(r'(.+)_(\d+\.\d+)\.png$', os.path.basename(p))
        by.setdefault(m.group(1), []).append((float(m.group(2)), p))
    for name, lst in by.items():
        lst.sort()
        pick = [lst[len(lst) // 2], lst[-1]] if len(lst) > 2 else lst
        for ts, p in pick:
            paths.append(p); labels.append(f'{name} {ts:.1f}s')
# pieces not rendered yet: their latest test stills from ep4/build/<piece>/test (marked TEST)
from ex_style4 import BUILD
done = {l.split(' ')[0] for l in labels}
for d in sorted(glob.glob(os.path.join(BUILD, '*', 'test'))):
    name = os.path.basename(os.path.dirname(d))
    if name in done:
        continue
    ts = sorted(glob.glob(os.path.join(d, 't_*.png')))
    for p in ([ts[len(ts) // 2], ts[-1]] if len(ts) > 2 else ts):
        paths.append(p); labels.append(f'{name} {os.path.basename(p)[2:-4]}s TEST')
print(contact_sheet(paths, f'{OUT_2D}/maps_contact.jpg', cols=6, w=480, labels=labels), len(paths))
