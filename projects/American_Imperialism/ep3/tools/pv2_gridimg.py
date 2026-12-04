"""Roll-out v2: grid images for hand-tracing cutout silhouettes (pv2_cut.PORTRAITS).

  python -X utf8 pv2_gridimg.py <photo> <ox> <oy> <s> [W H] -> ep3/build/v2/grid/<stem>.jpg
A crop of the photo from (ox, oy), scaled by s, W x H px (default 700 x 760), with a grid every 50 px (labels every 100).
A point (X, Y) on the grid image is the photo pixel (ox + X / s, oy + Y / s): the PORTRAITS convention.
  python -X utf8 pv2_gridimg.py --thumbs f1 f2 ...          -> a thumbnail sheet with each photo's size
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(EP3, 'build', 'v2', 'grid')
os.makedirs(OUT, exist_ok=True)


def find(f):
    for d in (os.path.join(EP3, 'img', 'archival'), os.path.join(EP3, '..', 'ep2', 'img', 'archival')):
        if os.path.exists(os.path.join(d, f)):
            return os.path.join(d, f)
    return f


def grid(f, ox, oy, s, W=700, H=760):
    im = Image.open(find(f)).convert('RGB')
    w, h = int(W / s), int(H / s)
    c = Image.new('RGB', (w, h), (255, 0, 255))
    c.paste(im.crop((ox, oy, ox + w, oy + h)), (0, 0))
    c = c.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(c)
    fn = ImageFont.load_default()
    for x in range(0, W, 50):
        d.line([(x, 0), (x, H)], fill=(255, 40, 40) if x % 100 == 0 else (60, 200, 255), width=1)
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(255, 255, 0), font=fn)
    for y in range(0, H, 50):
        d.line([(0, y), (W, y)], fill=(255, 40, 40) if y % 100 == 0 else (60, 200, 255), width=1)
        if y % 100 == 0:
            d.text((2, y + 2), str(y), fill=(255, 255, 0), font=fn)
    p = os.path.join(OUT, os.path.splitext(os.path.basename(f))[0] + '.jpg')
    c.save(p, quality=85)
    return p


def thumbs(fs, th=300):
    ims = []
    for f in fs:
        im = Image.open(find(f)).convert('RGB')
        k = th / im.height
        t = im.resize((int(im.width * k), th))
        d = ImageDraw.Draw(t)
        d.rectangle([0, th - 14, t.width, th], fill=(0, 0, 0))
        d.text((2, th - 13), f'{f[:22]} {im.width}x{im.height}', fill=(255, 255, 0))
        for x in range(0, t.width, int(t.width / 4) + 1):
            pass
        ims.append(t)
    cols = 5
    rows = (len(ims) + cols - 1) // cols
    cw = max(i.width for i in ims)
    sh = Image.new('RGB', (cw * cols, th * rows), (30, 30, 30))
    for i, t in enumerate(ims):
        sh.paste(t, ((i % cols) * cw, (i // cols) * th))
    p = os.path.join(OUT, '_thumbs.jpg')
    sh.save(p, quality=85)
    return p


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--thumbs':
        print(thumbs(a[1:]))
    else:
        print(grid(a[0], int(a[1]), int(a[2]), float(a[3]), *[int(x) for x in a[4:6]]))
