B = {
"home":[(0,0,37,100),(37,0,30,38),(67,0,33,38),(37,38,38,32),(75,38,25,32),(37,70,32,30),(69,70,31,30)],
}
from rows import R, boxes as _rb, describe_rows
for _k,_r in R.items(): B[_k]=_rb(_r)
def describe(boxes):
    out=[]
    for i,b in enumerate(boxes):
        x,y,w,h=b[:4]; kind=b[4] if len(b)>4 else None
        area=round(w*h/100) if kind!="circle" else round(3.14*w*h/400)
        shape={"circle":"circular inset drawn on top of its neighbors, ","slant":"slanted side edges, "}.get(kind,"")
        out.append(f"- Panel {i+1}: {shape}left {x}% to {x+w}% of the width, top {y}% to {y+h}% of the height (about {area}% of the page).")
    return "\n".join(out)
