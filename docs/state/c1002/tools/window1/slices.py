# slices for the readers: r/<page>_desk_1.. (1440 wide, up to 1700 high) and r/<page>_phone_1.. (three columns of 1500 beside one another)
import sys,glob,os
from PIL import Image
d=sys.argv[1]; os.makedirs(d+"/r",exist_ok=True); n=0
for p in sorted(glob.glob(d+"/*_1440.jpg")):
    k=os.path.basename(p)[:-9]; im=Image.open(p)
    if k=="sources": im=im.crop((0,0,1440,1500))
    im=im.crop((0,0,1440,im.height)); cuts=max(1,-(-(im.height-350)//1700))
    for i in range(cuts): im.crop((0,i*1700,1440,min(im.height,(i+1)*1700 if i<cuts-1 else im.height))).save(f"{d}/r/{k}_desk_{i+1}.jpg",quality=82); n+=1
for p in sorted(glob.glob(d+"/*_390.jpg")):
    k=os.path.basename(p)[:-8]; im=Image.open(p)
    if k=="sources": im=im.crop((0,0,390,1500))
    cs=[im.crop((0,y,390,min(im.height,y+1500))) for y in range(0,im.height,1500)]
    for i in range(0,len(cs),4):
        g=cs[i:i+4]; o=Image.new("RGB",(402*len(g),1500),"#888")
        for j,c in enumerate(g): o.paste(c,(402*j,0))
        o.save(f"{d}/r/{k}_phone_{i//4+1}.jpg",quality=82); n+=1
print(n,"files")
