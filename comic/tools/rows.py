R = {
"solution-brainstorming":[(60,[18,52,30]),(40,[40,35,25])],
"solution-refinement":[(30,[100]),(40,[60,40]),(30,[35,65])],
"checkpoints":[(30,[100]),(35,[45,25,30]),(35,[30,70])],
"cohort-repository":[(62,[100]),(38,[35,65])],
"introduction-to-framing":[(65,[70,30]),(35,[40,60])],
"problem-identification":[(55,[25,75]),(45,[30,40,30])],
"justification-defensibility":[(35,[30,70]),(25,[100]),(40,[25,45,30])],
"customer-identification":[(40,[60,40]),(60,[25,50,25])],
"domain-definition":[(55,[100]),(45,[30,40,30])],
"evidence-gathering":[(55,[35,65]),(45,[25,45,30])],
"elevator-pitch":[(70,[100]),(30,[40,60])],
"introduction-to-research":[(40,[62,38]),(25,[35,65]),(35,[45,55])],
"previous-solutions":[(58,[62,38]),(42,[38,62])],
"constraint-identification":[(34,[62,38]),(28,[68,32]),(38,[25,33,42])],
"data-collection":[(30,[22,50,28]),(42,[45,25,30]),(28,[100])],
}
def boxes(rows, slant=False):
    out=[]; y=0
    for h,ws in rows:
        x=0
        for w in ws:
            out.append((x,y,w,h,"slant") if slant and y>0 else (x,y,w,h)); x+=w
        y+=h
    return out
def describe_rows(rows):
    L=[]; y=0; n=1
    for ri,(h,ws) in enumerate(rows):
        parts=[]
        for w in ws: parts.append(f"panel {n} ({w}% wide)"); n+=1
        L.append(f"- Row {ri+1}: top {y}% to {y+h}% of the height ({h}% tall), containing " + ", ".join(parts) + ", left to right.")
        y+=h
    return "\n".join(L)
