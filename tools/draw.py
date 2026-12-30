import json, collections, math
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; D=ROOT+"tools/work/"; R=ROOT+"drawings/"
P=json.load(open(D+"parts.json"))
N=[("Side left","side_left","Side left","front edge = left, bottom edge = bottom","Removable cover: 4.5 mm holes for M4 screws. PRELIMINARY: 5.5 mm (screws) and 4.9 mm (rivets) belong to the folding handles (seller dimensions), check them first"),
("Bearing carrier","bearing_carrier","Bearing carrier (steel 4 mm)","front = left","Weld flush into the left frame. ASSUMED: two 8 mm stud holes (71 mm spacing), check against the bearing"),
("Partition","partition","Partition","front edge = left, bottom edge = bottom","30 mm hole and two 6.6 mm holes above and below it belong to the cast iron spit bearing. PRELIMINARY: 60 mm window and four 4.3 mm holes for the chamber light"),
("Side right","side_right","Side right","front edge = left, bottom edge = bottom","30 mm hole and two 6.6 mm holes above and below it belong to the cast iron spit bearing. PRELIMINARY: 5.5 mm (screws) and 4.9 mm (rivets) belong to the folding handles (seller dimensions), check them first"),
("Top","top","Top","left end = left, front edge = bottom","Seen from above. Countersink only the ten 4.5 mm holes from above, 90 degrees to 7.9 mm (M4 screws)"),
("Rear panel","rear","Rear panel","motor end = left, bottom edge = bottom (seen from the front)","PRELIMINARY: cable gland 20.5 mm, earth stud 6.5 mm and two 4.5 mm holes for the terminal box at the motor end"),
("Front hem","front_hem","Front hem","left end = left; origin at the lower edge",""),
("Control panel","control_panel","Control panel","left edge = left, bottom edge = bottom","PRELIMINARY: the controller opening is measured, both switch openings are assumed until the switches are bought"),
("Burner wall","burner_wall","Burner wall","motor end = left, lower edge = bottom (seen from the front)","Four openings 272 x 217 mm, corners R41. Transfer the 4.5 mm burner holes from the grille holes of the real reflectors"),("Bottom sheet","bottom_sheet","Bottom sheet, motor compartment to first container","left end = left, front edge = bottom",""),
("Motor bracket (preliminary)","motor_bracket","Motor bracket (3 layers of 2 mm)","front = left, bottom = bottom","PRELIMINARY: check the holes against the real gearbox before drilling"),
("Motor heat shield","motor_heat_shield","Motor heat shield","front = left, bottom = bottom","PRELIMINARY: drill the four 6.4 mm holes only when the bracket fits the gearbox"),
("Spit bearing (cast iron)","spit_bearing","Spit bearing, grey cast iron (2 pieces)","seen from the flange side, upright","Flange 8 mm thick, boss D30 x 10 mm on the far side, total 18 mm. Bore 20.2 mm through. Two holes: 5 mm, tapped M6"),
("Lamp plate","lamp_plate","Lamp plate","front = left, bottom = bottom","PRELIMINARY: 68 mm opening must match the lamp ring you buy"),
("Rail front","rail_front","Bottom rail front, 30 mm leg","left end = left, front edge = bottom","Seen from above. The three foot holes near x = 80, 758 and 1457 mm are countersunk from above for M8: 90 degrees, 16 mm at the top, 10 mm at the bottom"),
("Rail rear","rail_rear","Bottom rail rear, 30 mm leg","left end = left, 50 mm leg at the rear edge, pointing down","Seen from above. The three foot holes near x = 80, 758 and 1457 mm are countersunk from above for M8: 90 degrees, 16 mm at the top, 10 mm at the bottom"),
("Side sheet right","side_sheet_right","Side sheet right","wall side = right, front = bottom","Riveted from below to the right frame")]
f=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
pages=[]
for key,fn,title,ori,note in N:
    L=P[key]["lines"]; H=P[key]["holes"]
    x0=min(min(l[0],l[2]) for l in L); y0=min(min(l[1],l[3]) for l in L)
    L=[[l[0]-x0,l[1]-y0,l[2]-x0,l[3]-y0] for l in L]; H=[[h[0]-x0,h[1]-y0,h[2]] for h in H]; SL=[[q[0]-x0,q[1]-y0,q[2]-x0,q[3]-y0,q[4]] for q in P[key].get("slots",[])]
    W=max(max(l[0],l[2]) for l in L); T=max(max(l[1],l[3]) for l in L)
    x=["0","SECTION","2","HEADER","9","$INSUNITS","70","4","0","ENDSEC","0","SECTION","2","ENTITIES"]
    for l in L: x+=["0","LINE","8","CUT","10",str(l[0]),"20",str(l[1]),"30","0","11",str(l[2]),"21",str(l[3]),"31","0"]
    for h in H: x+=["0","CIRCLE","8","DRILL","10",str(h[0]),"20",str(h[1]),"30","0","40",str(h[2]/2)]
    for a,b,c,d,w in SL:
        t=math.atan2(d-b,c-a); r=w/2; u,v=-math.sin(t)*r,math.cos(t)*r; q=math.degrees(t)
        for k in (1,-1): x+=["0","LINE","8","CUT","10",str(a+k*u),"20",str(b+k*v),"30","0","11",str(c+k*u),"21",str(d+k*v),"31","0"]
        for X,Y,s0 in ((a,b,q+90),(c,d,q-90)): x+=["0","ARC","8","CUT","10",str(X),"20",str(Y),"30","0","40",str(r),"50",str(s0%360),"51",str((s0+180)%360)]
    open(R+fn+".dxf","w").write("\n".join(x+["0","ENDSEC","0","EOF",""]))
    m=max(W,T)*.03; r=max(W/900,1)
    svg=f'<svg viewBox="{-m} {-m} {W+2*m} {T+2*m}" preserveAspectRatio="xMidYMid meet">'
    svg+="".join(f'<line x1="{l[0]}" y1="{T-l[1]}" x2="{l[2]}" y2="{T-l[3]}" stroke="#000" stroke-width="{1.2*r}"/>' for l in L)
    svg+="".join(f'<circle cx="{h[0]}" cy="{T-h[1]}" r="{max(h[2]/2,2.6*r)}" fill="none" stroke="#c00" stroke-width="{.9*r}"/>' for h in H)+"".join(f'<line x1="{a}" y1="{T-b}" x2="{c}" y2="{T-d}" stroke="#000" stroke-width="{w}" stroke-linecap="round"/>' for a,b,c,d,w in SL)+"</svg>"
    slots="" if not SL else f'<p style="margin-top:6px"><b>{len(SL)} slots, {f(SL[0][4])} mm wide, ends R{f(SL[0][4]/2)}.</b> Centres of the two end radii, one pass from centre to centre:</p><table><tr><th>Slot</th><th>X1</th><th>Y1</th><th>X2</th><th>Y2</th></tr>'+"".join(f"<tr><td>{i+1}</td>"+"".join(f"<td>{f(t)}</td>" for t in q[:4])+"</tr>" for i,q in enumerate(SL))+"</table>"
    # group into rows
    left=[tuple(h) for h in H]; rows=[]
    while left:
        best=None
        for i in (0,1):
            g=collections.defaultdict(list)
            for h in left: g[(round(h[i],1),h[2])].append(h)
            k,v=max(g.items(),key=lambda t:len(t[1]))
            if best is None or len(v)>len(best[2]): best=(i,k,v)
        i,k,v=best
        for h in v: left.remove(h)
        rows.append((i,k,sorted(h[1-i] for h in v)))
    def row(i,k,v):
        if len(v)==1: return f"<tr><td>{f(v[0]) if i else f(k[0])}</td><td>{f(k[0]) if i else f(v[0])}</td><td>{f(k[1])}</td></tr>"
        a=", ".join(f(t) for t in v); return f"<tr><td>{a if i else f(k[0])}</td><td>{f(k[0]) if i else a}</td><td>{f(k[1])}</td></tr>"
    pages.append(f'<section><h1>{title}</h1><p><b>{f(W)} x {f(T)} mm</b>, {len(H)} holes. Origin: lower left. Orientation: {ori}.</p>'+(f'<p class="n">{note}</p>' if note else "")+svg+"<table><tr><th>X from left (mm)</th><th>Y from bottom (mm)</th><th>Dia.</th></tr>"+"".join(row(*q) for q in rows)+"</table>"+slots+"</section>")
    print(fn,f(W),"x",f(T),len(H))
pts=[(0,0),(570,0),(570,300),(380,530),(0,530)]
lab=[("Bottom","570","45 / 45",285,22),("Rear","300","45 / 19.8",545,150),("Slope","298.3","19.8 / 25.2",455,395),("Top","380","25.2 / 45",190,500),("Front","530","45 / 45",28,265)]
inn=[(20,20),(550,20),(550,292.8),(370.6,510),(20,510)]
pg=lambda a:" ".join(f"{x},{530-y}" for x,y in a)
sv='<svg viewBox="-20 -20 610 570"><polygon points="'+pg(pts)+'" fill="none" stroke="#000" stroke-width="1.5"/><polygon points="'+pg(inn)+'" fill="none" stroke="#000"/>'+"".join(f'<line x1="{a[0]}" y1="{530-a[1]}" x2="{b[0]}" y2="{530-b[1]}" stroke="#000"/>' for a,b in zip(pts,inn))+"</svg>"
pages.append('<section><h1>Welded frames (3 pieces)</h1><p><b>570 x 530 mm outside</b>, same outside lengths and mitre cuts for all. Drawn with front = left, bottom = bottom.</p><p>Motor compartment: 1 left and 1 mirrored for the partition, plain steel angle <b>30 x 30 x 3</b>. Right side of the chamber: 1 piece, same hand as the partition frame, stainless angle <b>20 x 20 x 3</b> (drawn).</p><p class="n">Grind the welds flush on the outer faces, the panels lie on them. Drill the rivet holes from the panels after welding. Paint the steel frames before cladding.</p>'+sv+"<table><tr><th>Part</th><th>Steel 30 x 30 x 3</th><th>Stainless 20 x 20 x 3</th><th>Outside length (mm)</th><th>Mitre cuts (degrees from square)</th></tr>"+"".join(f"<tr><td>{a}</td><td>2</td><td>1</td><td>{b}</td><td>{c}</td></tr>" for a,b,c,_,_ in lab)+"</table></section>")
css="@page{size:A4 landscape;margin:12mm}body{font:11px Helvetica,Arial;margin:0}section{page-break-after:always}h1{font-size:18px;margin:0 0 4px}p{margin:2px 0}.n{color:#c00;font-weight:bold}svg{width:100%;height:82mm;margin:6px 0}table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:2px 5px;text-align:left}"
open(D+"drill.html","w").write(f"<!doctype html><meta charset=utf-8><title>Drill plan</title><style>{css}</style>"+"".join(pages))
# angle bars
cuts=[c for n,c in json.load(open(D+"angles.json"))]
bars=[]
for c in sorted(cuts,reverse=True):
    for b in bars:
        if sum(b)+3*len(b)+c<=2000: b.append(c); break
    else: bars.append([c])
for b in bars: print(sum(b)+3*(len(b)-1),b)
