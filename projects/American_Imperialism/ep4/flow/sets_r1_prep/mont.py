import sys, os
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; cols=int(sys.argv[2]); paths=sys.argv[3:]
W,H=560,315; pad=6; lab=24
rows=(len(paths)+cols-1)//cols
o=Image.new("RGB",(cols*(W+pad)+pad,rows*(H+lab+pad)+pad),(30,30,30)); d=ImageDraw.Draw(o); f=ImageFont.load_default(size=16)
for i,p in enumerate(paths):
    x=pad+(i%cols)*(W+pad); y=pad+(i//cols)*(H+lab+pad)
    im=Image.open(p).convert("RGB"); im.thumbnail((W,H)); o.paste(im,(x,y+lab))
    n=os.path.basename(p).replace("sprite_","").replace(".jpg","").replace(".png","")
    d.text((x+4,y+3),n,fill=(240,240,240),font=f)
o.save(out,quality=88); print(o.size)
