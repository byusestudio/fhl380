import sys,os; sys.path.insert(0,os.path.dirname(__file__))
from boxes import B
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
W,H=1920,1080; g=14
try: F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",90)
except: F=ImageFont.load_default()
for num,boxes in B.items():
    im=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(im)
    order=sorted(range(len(boxes)),key=lambda i:(len(boxes[i])>4 and boxes[i][4]=='circle'))
    for i in order:
        b=boxes[i]
        x,y,w,h=b[:4]; kind=b[4] if len(b)>4 else None
        x0,y0,x1,y1=x*W/100+g,y*H/100+g,(x+w)*W/100-g,(y+h)*H/100-g
        if kind=="circle":
            d.ellipse([x0,y0,x1,y1],fill=(205,205,205),outline="black",width=10)
        elif kind=="slant":
            s=30; d.polygon([(x0+s,y0),(x1+s,y0),(x1-s,y1),(x0-s,y1)],fill=(225,225,225),outline="black",width=10)
        else:
            d.rectangle([x0,y0,x1,y1],fill=(225,225,225),outline="black",width=10)
        d.text(((x0+x1)/2,(y0+y1)/2),str(i+1),fill=(90,90,90),font=F,anchor="mm")
    im.save(os.path.join(out,f"01-{num}-layout.png"))
print("ok",len(B))
