# one still a page for the review: the desk at 760 wide beside the phone at 270, both cut at the height of 2600; usage: pagestills.py <from> <to>
import sys,glob,os
from PIL import Image
src,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); tot=0
for p in sorted(glob.glob(src+"/*_1440.jpg")):
    k=os.path.basename(p)[:-9]
    if k[0] in "sx" and k[1:].isdigit(): continue
    a=Image.open(p).convert("RGB"); a=a.crop((0,0,1440,min(a.height,4700))); a=a.resize((830,round(a.height*830/1440)),Image.LANCZOS)
    q=f"{src}/{k}_390.jpg"; im=[a]
    if os.path.exists(q):
        b=Image.open(q).convert("RGB"); H=max(a.height,900); lim=round(H*390/300); 
        for y in range(0,min(b.height,lim*2),lim): im.append(b.crop((0,y,390,min(b.height,y+lim))).resize((300,round((min(b.height,y+lim)-y)*300/390)),Image.LANCZOS))
    H=max(i.height for i in im); o=Image.new("RGB",(sum(i.width+14 for i in im)-14,H),"#9a9a96"); x=0
    for i in im: o.paste(i,(x,0)); x+=i.width+14
    f=f"{dst}/{k}.jpg"; o.save(f,quality=56,optimize=True); tot+=os.path.getsize(f)
print(len(os.listdir(dst)),"stills",tot//1024,"KB")
