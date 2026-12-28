import json,collections,math
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; D=ROOT+"tools/work/"
P=json.load(open(D+"parts.json"))
f=lambda v:(("%.1f"%(v+0.0)).rstrip("0").rstrip(".") or "0").replace("-0","0" if abs(v)<.05 else "-0").replace(".",",")
VW,VH=396,214; K="#111"; RD="#c0260a"; BL="#1c5fa8"
def T(x,y,s,a="middle",rot=0,c=K,z=2.7,b=""): return f'<text x="{x:.2f}" y="{y:.2f}" font-size="{z}" text-anchor="{a}" fill="{c}" {b} '+(f'transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else "")+f'>{s}</text>'
def Ln(x1,y1,x2,y2,w=.35,c=K,d=""): return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else "")+"/>"
def Re(x,y,w,h,fill="none",sw=.45,d=""): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{K}" stroke-width="{sw}"'+(f' stroke-dasharray="{d}"' if d else "")+"/>"
def Ci(x,y,r,c=K,w=.35,d=""): return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{d}"' if d else "")+"/>"
def Pg(p,fill="none",w=.45): return '<polygon points="'+" ".join(f"{x:.2f},{y:.2f}" for x,y in p)+f'" fill="{fill}" stroke="{K}" stroke-width="{w}"/>'
def ar(x,y,a): r=math.radians(a); q=lambda t:(x-2.2*math.cos(r+t),y-2.2*math.sin(r+t)); (a1,b1),(a2,b2)=q(.17),q(-.17); return f'<polygon points="{x:.2f},{y:.2f} {a1:.2f},{b1:.2f} {a2:.2f},{b2:.2f}" fill="{BL}"/>'
def HD(x1,x2,yl,s,y1=None,y2=None):
    o="".join(Ln(x,y,x,yl+(1.2 if yl>y else -1.2),.15,BL) for x,y in ((x1,y1),(x2,y2)) if y is not None)
    if abs(x2-x1)<9: return o+Ln(min(x1,x2)-5,yl,max(x1,x2)+5,yl,.18,BL)+ar(min(x1,x2),yl,0)+ar(max(x1,x2),yl,180)+T(max(x1,x2)+6,yl+1,s,"start",0,BL)
    return o+Ln(x1,yl,x2,yl,.18,BL)+ar(min(x1,x2),yl,180)+ar(max(x1,x2),yl,0)+T((x1+x2)/2,yl-.9,s,c=BL)
def VD(y1,y2,xl,s,x1=None,x2=None):
    o="".join(Ln(x,y,xl+(1.2 if xl>x else -1.2),y,.15,BL) for x,y in ((x1,y1),(x2,y2)) if x is not None); a,b=min(y1,y2),max(y1,y2)
    if b-a<9: return o+Ln(xl,a-5,xl,b+5,.18,BL)+ar(xl,a,90)+ar(xl,b,-90)+T(xl+1.2,a-3,s,"start",0,BL)
    return o+Ln(xl,a,xl,b,.18,BL)+ar(xl,a,-90)+ar(xl,b,90)+T(xl-.9,(a+b)/2,s,rot=-90,c=BL)
def LD(x,y,tx,ty,s,a="start"): return Ln(x,y,tx,ty,.18,BL)+T(tx+(1 if a=="start" else -1),ty+.9,s,a,c=BL)
def CL(x1,y1,x2,y2): return Ln(x1,y1,x2,y2,.15,"#777","4 1 1 1")
def spread(v,g):
    c=[]
    for x in v:
        c.append([[x],x])
        while len(c)>1 and c[-2][1]+(len(c[-2][0])-1)*g/2+g>c[-1][1]-(len(c[-1][0])-1)*g/2: b=c.pop(); c[-1][0]+=b[0]; c[-1][1]=sum(c[-1][0])/len(c[-1][0])
    return [m+(i-(len(q)-1)/2)*g for q,m in c for i in range(len(q))]
SC=[(2,"2:1"),(1,"1:1"),(.5,"1:2"),(.4,"1:2,5"),(1/3,"1:3"),(.2,"1:5"),(.1,"1:10")]
def flat(key,extra="",maxs=2,up=0,slotdim=False):
    L,H=P[key]["lines"],P[key]["holes"]; x0=min(min(l[0],l[2]) for l in L); y0=min(min(l[1],l[3]) for l in L)
    L=[[l[0]-x0,l[1]-y0,l[2]-x0,l[3]-y0] for l in L]; H=[[h[0]-x0,h[1]-y0,h[2]] for h in H]; W=max(max(l[0],l[2]) for l in L); G=max(max(l[1],l[3]) for l in L)
    s,sn=next((a,b) for a,b in SC if a<=maxs and W*a<=348 and G*a<=178); ox=28+(348-W*s)/2; oy=VH-23-(178-G*s)/2-up; X=lambda x:ox+x*s; Y=lambda y:oy-y*s
    SL=[[q[0]-x0,q[1]-y0,q[2]-x0,q[3]-y0,q[4]] for q in P[key].get("slots",[])]; so=""
    for a,b,c,d,w in SL:
        t=math.atan2(d-b,c-a); r=w/2*s; u,v=-math.sin(t)*r,-math.cos(t)*r; x1,y1,x2,y2=X(a),Y(b),X(c),Y(d)
        so+=f'<path d="M{x1+u:.2f} {y1+v:.2f}L{x2+u:.2f} {y2+v:.2f}A{r:.2f} {r:.2f} 0 0 1 {x2-u:.2f} {y2-v:.2f}L{x1-u:.2f} {y1-v:.2f}A{r:.2f} {r:.2f} 0 0 1 {x1+u:.2f} {y1+v:.2f}Z" fill="none" stroke="{K}" stroke-width=".35"/>'+CL(x1,y1,x2,y2)
    if callable(extra): extra=extra(X,Y,s,SL)
    o=so+"".join(Ln(X(l[0]),Y(l[1]),X(l[2]),Y(l[3]),.45) for l in L); ds=sorted({h[2] for h in H}); let={d:"ABCDEFGHJK"[i] for i,d in enumerate(ds)}
    vl=collections.defaultdict(list)
    for l in L:
        n=math.hypot(l[2]-l[0],l[3]-l[1])
        for p in ((l[0],l[1]),(l[2],l[3])): vl[(round(p[0],1),round(p[1],1))].append(n)
    vs=[p for p,n in vl.items() if max(n)>=4.5]
    for ax in (0,1):
        q={}
        for p in vs: q.setdefault(round(p[ax],1),[K,p[1-ax]]); q[round(p[ax],1)][1]=min(q[round(p[ax],1)][1],p[1-ax])
        for h in H:
            k=round(h[ax],1)
            if k not in q: q[k]=[RD,h[1-ax]]
            q[k][1]=min(q[k][1],h[1-ax])
        if slotdim:
            for z in SL:
                for p in (z[:2],z[2:4]): k=round(p[ax],1); q.setdefault(k,[K,p[1-ax]]); q[k][1]=min(q[k][1],p[1-ax])
        ks=sorted(q); pos=spread([X(k) for k in ks],3.05) if ax==0 else [-t for t in spread([-Y(k) for k in ks],3.05)]
        for k,t in zip(ks,pos):
            c,m=q[k]
            if ax==0: o+=Ln(X(k),Y(m),X(k),oy+2,.07,"#999")+f'<path d="M{X(k):.2f} {oy+2:.2f}V{oy+3.5:.2f}L{t:.2f} {oy+8:.2f}V{oy+9.5:.2f}" fill="none" stroke="{c}" stroke-width=".15"/>'+T(t+.9,oy+10.3,f(k),"end",-90,c,2.6)
            else: o+=Ln(X(m),Y(k),ox-2,Y(k),.07,"#999")+f'<path d="M{ox-2:.2f} {Y(k):.2f}H{ox-3.5:.2f}L{ox-8:.2f} {t:.2f}H{ox-9.5:.2f}" fill="none" stroke="{c}" stroke-width=".15"/>'+T(ox-10.3,t+.9,f(k),"end",0,c,2.6)
    for h in H:
        x,y,r=X(h[0]),Y(h[1]),h[2]/2*s; o+=Ci(x,y,max(r,.45),RD,.25)+(Ln(x-r-.8,y,x+r+.8,y,.1,RD)+Ln(x,y-r-.8,x,y+r+.8,.1,RD))+(T(x+max(r,.45)+.4,y-max(r,.45)-.2,let[h[2]],"start",0,RD,2.2))
    o+=HD(X(0),X(W),Y(G)-7,f(W),Y(G)-1,Y(G)-1)+VD(Y(0),Y(G),X(W)+9,f(G),X(W)+1,X(W)+1)
    n=collections.Counter(h[2] for h in H); return o+extra,sn," &nbsp; ".join(f'<b style="color:{RD}">{let[d]}</b> Ø{f(d)} ({n[d]}x)' for d in ds)
S=[]  # id,title,material,qty,scale,svg,notes,legend,dxf
VOR='<b class="v">VORLÄUFIG:</b> '
def sheet(i,t,mat,q,key=None,note="",dxf="",**k):
    if key: sv,sn,lg=flat(key,**k)
    else: sv,sn,lg=k["svg"],k["scale"],k.get("legend","")
    S.append((i,t,mat,q,sn,sv,note,lg,dxf))
AL="Aluminium 2 mm"; ORD="Rote Maße gehören zu Bohrungen, schwarze zur Kontur. Alle ab der linken unteren Ecke."
# frames
def frame(ox,oy,s,off,name,carrier=False,th=()):
    pt=[(0,0),(570,0),(570,300),(380,530),(0,530)]; n=len(pt); inn=[]
    for i in range(n):
        a,b,c=pt[i-1],pt[i],pt[(i+1)%n]; e=[]
        for p,q in ((a,b),(b,c)):
            l=math.hypot(q[0]-p[0],q[1]-p[1]); nx,ny=-(q[1]-p[1])/l,(q[0]-p[0])/l; e.append((nx,ny,nx*p[0]+ny*p[1]+off))
        d=e[0][0]*e[1][1]-e[0][1]*e[1][0]; inn.append(((e[0][2]*e[1][1]-e[1][2]*e[0][1])/d,(e[0][0]*e[1][2]-e[1][0]*e[0][2])/d))
    X=lambda x:ox+x*s; Y=lambda y:oy-y*s; q=lambda z:[(X(x),Y(y)) for x,y in z]
    o=Pg(q(pt),"#eef0f2")+Pg(q(inn),"#fff")+"".join(Ln(X(a[0]),Y(a[1]),X(b[0]),Y(b[1]),.3) for a,b in zip(pt,inn))
    if carrier: o+=Pg(q([(30,240),(540,240),(540,289),(531,300),(30,300)]),"#dfe6ee")+Ci(X(230),Y(270),11*s)+"".join(Ci(X(y),Y(270),4*s) for y in (194.5,265.5))+VD(Y(0),Y(240),X(90),"240",X(90),X(90))+VD(Y(240),Y(300),X(90),"60")+HD(X(0),X(230),Y(200),"230",Y(200),Y(268))+HD(X(194.5),X(265.5),Y(325),"71",Y(272),Y(272))
    for y,z in th: o+=Ci(X(y),Y(z),.6,RD,.3)
    o+=HD(X(0),X(570),Y(0)+9,"570",Y(0)+1,Y(0)+1)+HD(X(0),X(380),Y(530)-7,"380",Y(530)-1,Y(530)-1)+VD(Y(0),Y(530),X(0)-8,"530",X(0)-1,X(0)-1)+VD(Y(0),Y(300),X(570)+9,"300",X(570)+1,X(570)+1)
    o+=T(X(490),Y(432),"298,3",rot=50.4,c=BL)+T(X(26+off),Y(22+off),"45°/45°","start",z=2.4)+T(X(544-off),Y(22+off),"45°/45°","end",z=2.4)+T(X(535-off),Y(292),"19,8°","end",z=2.4)+T(X(372),Y(500-off),"25,2°","end",z=2.4)+T(X(26+off),Y(500-off),"45°/45°","start",z=2.4)
    return o+T(X(285),Y(0)+18,name,z=3.6,b='font-weight="bold"')
Lp=lambda x,y,w,h,t:Pg([(x,y),(x+t,y),(x+t,y+h-t),(x+w,y+h-t),(x+w,y+h),(x,y+h)],"#dfe3e7")
cov=[(12,71),(12,246),(12,421),(67,518),(190,518),(313,518),(418,465),(521,341),(558,64),(558,236),(285,12)]
sheet("frL","Rahmen links mit Lagerträger","Stahlwinkel 30 x 30 x 3, Flachstahl 60 x 3",1,scale="1:3",svg=frame(60,188,1/3,30,"Ansicht von innen, vorne = links",True,cov)+Lp(300,40,30,30,3)+HD(300,330,78,"30",71,71)+VD(40,70,292,"30",299,299)+T(315,88,"Winkel 1:1",z=3.2)+T(290,108,"Rote Punkte: Kernloch 3,3 mm, Gewinde M4",a="start",c=RD)+T(290,113,"(Lage siehe Blatt Deckel links)",a="start",c=RD),note="Alle fünf Stäbe außen auf Länge und Gehrung sägen, flach auf einer Schablone heften, Diagonalen prüfen, schweißen. Lagerträger und M8-Bolzen außen bündig schleifen. Lochbild 71 mm am gekauften Lager prüfen. Vier M5-Muttern innen unten anschweißen, Lage siehe Blatt Deckel links (Ø5,5).")
sheet("frR","Rahmen Trennwand und rechts","Stahlwinkel 30 x 30 x 3 / VA-Winkel 20 x 20 x 3","je 1",scale="1:3,5",svg=frame(24,184,1/3.5,30,"Trennwand, Stahl 30 x 30 x 3")+frame(222,184,1/3.5,20,"Garraum rechts, VA 20 x 20 x 3"),note="Die Zeichnung zeigt beide Rahmen von rechts gesehen. Der Rahmen der Trennwand ist das Spiegelbild des linken Rahmens: Die anliegende Fläche zeigt zum Garraum. Nietlöcher nach dem Schweißen von den Blechen übertragen.")
sheet("carrier","Lagerträger","Stahl 3 mm",1,"Bearing carrier","Bündig in den linken Rahmen schweißen. "+VOR+"zwei Löcher Ø8 im Abstand 71 mm erst am gekauften Lager UFL004 prüfen.","bearing_carrier.dxf")
def railx(y): return Lp(300,y,30,50,3).replace("polygon points","polygon points") 
prof=Pg([(186,30),(216,30),(216,33),(189,33),(189,80),(186,80)],"#dfe3e7")+HD(186,216,24,"30",29,29)+VD(30,80,178,"50",185,185)+T(201,90,"Profil 1:1, Wandstärke 3",z=3.2)+Pg([(262,30),(276,30),(279,33),(262,33)],"#dfe3e7")+Pg([(292,30),(306,30),(306,33),(289,33)],"#dfe3e7")+HD(276,292,24,"Ø16",29,29)+HD(279,289,42,"Ø10",34,34)+T(284,52,"Fußloch 90° gesenkt, 1:1",z=3.2)
RN="Vor dem Bohren einen GN-Behälter nachmessen (Korpus höchstens 507 mm lang). Die drei Löcher bei x = 79, 757,5 und 1456 mm von oben für M8 senken."
sheet("railF","Schiene vorne (30-mm-Schenkel, von oben)","Aluwinkel 50 x 30 x 3",1,"Rail front",RN+" Der 50-mm-Schenkel sitzt an der Vorderkante und zeigt nach unten.","rail_front.dxf",extra=prof,up=-45)
sheet("railR","Schiene hinten (30-mm-Schenkel, von oben)","Aluwinkel 50 x 30 x 3",1,"Rail rear",RN+" Der 50-mm-Schenkel sitzt an der Hinterkante und zeigt nach unten.","rail_rear.dxf",extra=prof,up=-45)
sheet("bottom","Bodenblech Motorraum",AL,1,"Bottom sheet","12 Schlitze, 6 mm breit, Enden R3: bemaßt sind die Mittelpunkte der Enden. Mit 6-mm-Fräser in einem Zug fräsen. Von unten verschrauben, Schlitze freihalten.","bottom_sheet.dxf",slotdim=True)
sheet("sidesh","Randblech rechts",AL,1,"Side sheet right","Von unten an den rechten Rahmen nieten.","side_sheet_right.dxf")
sheet("part","Trennwand",AL,1,"Partition","Ansicht von rechts (Garraum), vorne = links. "+VOR+"Fenster 60 mm und vier Löcher Ø4,3 gehören zur Lampe.","partition.dxf")
sheet("sideR","Seitenblech rechts",AL,1,"Side right","Ansicht von außen, vorne = links. "+VOR+"Ø5,5 und Ø4,9 gehören zu den Klappgriffen, erst am echten Griff prüfen.","side_right.dxf")
sheet("rear","Rückwand",AL,1,"Rear panel","Ansicht von vorne, Motorraum = links. "+VOR+"Kabelverschraubung, Erdungsbolzen und Klemmdose am Motorende.","rear.dxf")
sheet("burner","Brennerwand",AL,1,"Burner wall",VOR+"<b>nicht zuschneiden</b>, bevor die Strahler gemessen sind und ihr Einsatz geklärt ist. Ansicht von vorne, Motorraum = links.","burner_wall.dxf")
def bars():
    o=Lp(40,40,20,20,2)+HD(40,60,34,"20",39,39)+VD(40,60,33,"20",39,39)+T(50,72,"Aluwinkel 20 x 20 x 2, 1:1",z=3.2); y=95
    for i,(n,l) in enumerate((("Außenwinkel Rückwand oben",1517),("Außenwinkel Brennerwand unten",1517),("Außenwinkel Brennerwand oben",1517),("Dachwinkel hinten, innen",1333),("Winkel Vorderblende, Garraum",1333),("Winkel Vorderblende, Motorraum",94))): o+=Re(110,y,l/6,3.4,"#dfe3e7")+HD(110,110+l/6,y-2.5,f(l))+T(105,y+2.8,f"{i+1}  {n}","end",z=3.1); y+=18
    return o
sheet("angles","Aluwinkel","Aluwinkel 20 x 20 x 2","6 Stück",scale="1:6",svg=bars(),note="Alle Enden gerade absägen. Löcher beim Zusammenbau durch die Bleche hindurch bohren, nicht vorher anreißen.")
def bear():
    a,b=300,107; s=2; o=Re(a,b-70,16,140,"#dfe3e7")+Re(a+16,b-30,20,60,"#dfe3e7")+Re(a,b-20.2,36,40.4,"#fff")
    for z in (-52,52): o+=Re(a,b+z-4.2,16,8.4,"#fff",.3)
    return o+CL(a-6,b,a+44,b)+HD(a,a+16,b-77,"8",b-71,b-71)+HD(a,a+36,b+80,"18",b+71,b+31)+VD(b-30,b+30,a+50,"Ø30",a+37,a+37)+VD(b-20.2,b+20.2,a-8,"Ø20,2",a-1,a-1)+LD(a+8,b-52,a+48,b-58,"M5 (Kernloch 4,2)")+T(a+18,b+92,"Schnitt",z=3.4)
sheet("bearing","Spießlager","Grauguss",2,"Spit bearing (cast iron)","Flansch 40 x 70 mm, Enden R9, Seiten R20. Bohrung 20,2 mm durchgehend: Welle vorher messen, sie muss leicht laufen. Flansch rechts höchstens 8 mm, Zapfen an der Trennwand höchstens 10 mm.","spit_bearing.dxf",extra=bear())
def shaft():
    a,b=80,80; o=Re(a,b-10,174,20,"#dfe3e7")+Re(a+164,b-17.5,55,35,"none")+Re(a+164,b-15.5,10,31,"#c9d3dd")+Ln(a+174,b-15.5,a+219,b-15.5,.25)+Ln(a+174,b+15.5,a+219,b+15.5,.25)+Re(a+164,b-10,10,20,"#dfe3e7")
    o+=CL(a-6,b,a+226,b)+HD(a,a+174,b+30,"174",b+11,b+18)+HD(a+164,a+219,b-26,"55",b-18,b-18)+HD(a+164,a+174,b-34,"10",b-18,b-16)+HD(a+174,a+219,b+38,"45 Stecktiefe",b+16,b+18)+HD(a,a+219,b+48,"219",b+11,b+18)+VD(b-10,b+10,a-10,"Ø20",a-1,a-1)+LD(a+169,b-12,a+130,b-45,"Scheibe 10 dick, Bohrung Ø20, rundum schweißen","end")
    c,e=330,170; o+=Re(c-17.5,e-17.5,35,35,"#dfe3e7")+Re(c-15.5,e-15.5,31,31,"#fff")+HD(c-17.5,c+17.5,e-25,"35",e-18,e-18)+HD(c-15.5,c+15.5,e+27,"31",e+16,e+16)+T(c,e+37,"Hülse von rechts",z=3.4)
    for x1,x2,n in ((0,25,"Lager UFL004"),(28,53.3,"Kettenrad 45 Z"),(144,162,"Gusslager")): o+=Re(a+x1,150,x2-x1,14,"#f0f2f4",.25)+T(a+(x1+x2)/2,170,n,z=2.7)
    return o+T(a+85,144,"Sitze auf der Welle, von links gemessen: 0-25 / 28-53,3 / 144-162",z=2.9)
sheet("shaft","Antriebswelle mit Hülse","1.4301: Rundstahl D20, Vierkantrohr 35 x 35 x 2, Scheibe aus D30",1,scale="1:1",svg=shaft(),note="Vor dem Zuschneiden prüfen, ob das Spießrohr leicht in die Hülse gleitet (Schweißnaht innen entgraten). Hülse genau rund zur Welle ausrichten. Passfedernut oder Klemmung passend zum gekauften Kettenrad.")
sheet("bracket","Motorhalter",AL,"3 Lagen","Motor bracket (preliminary)",VOR+"erst nach dem Messen des Motors fertigen, die Löcher für das Getriebe fehlen noch. Drei Lagen vernieten, zusammen 6 mm. Langlöcher spannen die Kette (±6 mm).","motor_bracket.dxf",maxs=1)
sheet("mshield","Hitzeschutzblech Motor",AL,1,"Motor heat shield",VOR+"die vier Löcher Ø6,4 hängen vom echten Motorhalter ab.","motor_heat_shield.dxf")
sheet("lamp","Lampenblech",AL,1,"Lamp plate",VOR+"Ausschnitt 68 mm muss zum gekauften Einbauring passen.","lamp_plate.dxf",maxs=1)
sheet("panel","Bedienblende",AL,1,"Control panel",VOR+"Ausschnitte erst nach dem Messen von Regler und Schaltern. Die 14 Löcher Ø4,1 für die M4-Schrauben auf 4,5 mm aufbohren.","control_panel.dxf")
sheet("top","Dach",AL,1,"Top","Ansicht von oben, vorne = unten. Nur die zehn Löcher Ø4,5 von oben 90° auf 7,9 mm senken (M4), Nietlöcher nicht senken.","top.dxf")
sheet("hem","Vorderblende",AL,1,"Front hem","Ansicht von vorne, Motorraum = links.","front_hem.dxf")
P["HS"]={"lines":[[0,0,1345,0],[1345,0,1345,200],[1345,200,0,200],[0,200,0,0]],"holes":[[55+308.75*i,y,7] for i in range(5) for y in (20,160)]}
sheet("hshield","Hitzeschutzblech Dach","Stahlblech 1 mm, nicht verzinkt",1,"HS","Mit zehn Distanzhülsen 22 mm unter das Dach hängen. Vorne = unten.")
def spit():
    s=.2; a,b=60,60; o=Re(a,b-3,1275*s,6,"#dfe3e7"); xs=[175+154.1667*i for i in range(7)]+[1245]
    for x in xs: o+=Ci(a+x*s,b,.7,RD,.3)+Ln(a+x*s,b+1,a+x*s,b+8,.1,"#999")+T(a+x*s+.9,b+9,f(x),"end",-90,RD,2.8)
    o+=HD(a,a+255,b-12,"1275",b-4,b-4)+T(a-4,b+1,"Antrieb","end",z=3)+T(a+259,b+1,"Steckzapfen","start",z=3)+T(a+127,b+26,"Lage der Löcher ab linkem Rohrende, 1:5",z=3.2)
    c,e=110,150; o+=Re(c-15,e-15,30,30,"#dfe3e7")+Re(c-13,e-13,26,26,"#fff")+HD(c-15,c+15,e-22,"30",e-16,e-16)+HD(c-13,c+13,e+24,"26",e+14,e+14)+T(c,e+34,"Querschnitt 1:1",z=3.2)
    a,b=200,150; o+=Re(a,b-15,60,30,"#dfe3e7")+Re(a,b-13,60,26,"#fff",.25)+Re(a,b-13,62,26,"#c9d3dd")+Re(a,b-10.1,62,20.2,"#fff",.3)+CL(a+32,b-22,a+32,b+22)+Re(a+28.8,b-15,6.4,30,"none",.3)+HD(a,a+62,b+30,"62",b+14,b+14)+HD(a+32,a+62,b-24,"32",b-16,b-14)+LD(a+61,b+8,a+80,b+20,"Naht außen, bündig verschleifen")+T(a+30,b+40,"rechtes Ende mit Stopfen, Schnitt 1:1",z=3.2)
    return o
sheet("spit","Spießrohr","Vierkantrohr 30 x 30 x 2, 1.4301",1,scale="1:5",svg=spit(),legend=f'<b style="color:{RD}">7x</b> Ø8,5 durchgehend &nbsp; <b style="color:{RD}">1x</b> Ø6,4 durchgehend bei 1245',note="Stopfen einsetzen und schweißen, erst danach das Querloch Ø6,4 durch Rohr, Stopfen und Zapfen gemeinsam bohren. Der Stopfen steht rechts 2 mm über.")
def pin():
    a,b=80,60; o=Re(a,b-10,168,20,"#dfe3e7")+Re(a+168,b-21,14,42,"#dfe3e7")+CL(a-6,b,a+190,b)
    for x,r in ((30,3.2),(105,2.1)): o+=Ci(a+x,b,r,RD)
    o+=HD(a,a+30,b+18,"30",b+11,b+4)+HD(a,a+105,b+26,"105",b+11,b+3)+HD(a,a+168,b+34,"168",b+11,b+22)+HD(a,a+182,b+43,"182",b+11,b+22)+VD(b-10,b+10,a-10,"Ø20",a-1,a-1)+VD(b-21,b+21,a+196,"Ø42",a+183,a+183)+LD(a+32,b-2,a+45,b-20,"Ø6,4 quer")+LD(a+106,b-1.5,a+118,b-20,"Ø4,2 quer (Splint)")+T(a+90,b+54,"Steckzapfen",z=3.8,b='font-weight="bold"')
    a,b=120,158; o+=Re(a,b-13,62,26,"#dfe3e7")+Re(a,b-10.1,62,20.2,"#fff",.3)+Re(a+26.8,b-13,6.4,26,"none",.3)+CL(a-5,b,a+68,b)+HD(a,a+30,b-20,"30",b-14,b-14)+HD(a,a+62,b+22,"62",b+14,b+14)+VD(b-10.1,b+10.1,a+76,"Ø20,2",a+63,a+63)+VD(b-13,b+13,a-10,"Ø26",a-1,a-1)+LD(a+30,b-11,a+48,b-30,"Ø6,4 quer")+T(a+31,b+34,"Stopfen, Schnitt",z=3.8,b='font-weight="bold"')
    return o
sheet("pin","Steckzapfen und Stopfen","1.4301: Rundstahl D20 und D30","je 1",scale="1:1",svg=pin(),note="Stopfen außen an das Innenmaß des Spießrohrs anpassen (26 mm, vorher messen). Statt des Kopfes Ø42 geht auch ein angeschweißter Quergriff aus Rundstahl D8.")
def fork():
    a,b=70,75; o=Re(a,b-17.5,40,35,"#dfe3e7")+"".join(Re(a+16,b+q,8,36.5,"#c9d3dd") for q in (-54,17.5))
    for y in (-50,50): o+=Pg([(a+24,b+y-4),(a+216,b+y-4),(a+232,b+y),(a+216,b+y+4),(a+24,b+y+4)],"#dfe3e7")
    o+=Ci(a+20,b,4.2,RD)+CL(a-6,b,a+60,b)+HD(a,a+40,b+66,"40",b+18,b+18)+HD(a+24,a+232,b+66,"208",b+55,b+51)+HD(a+216,a+232,b-61,"16",b-55,b-51)+HD(a,a+20,b-61,"20",b-18,b-5)+VD(b-50,b+50,a+246,"100",a+233,a+233)+VD(b-17.5,b+17.5,a-9,"35",a-1,a-1)+LD(a+120,b-46,a+130,b-30,"Zinken Ø8")+LD(a+22,b+36,a+60,b+30,"Querstück Ø8, 2x 36,5")+LD(a+23,b-3,a+60,b-8,"Ø8,4, darüber Mutter M8 aufschweißen")+T(a+110,b+78,"Ansicht von oben",z=3.4)
    a,b=70,180; o+=Re(a,b-17.5,40,35,"#dfe3e7")+Re(a+13.5,b-24,13,6.5,"#c9d3dd")+Re(a+16,b-4,8,8,"#c9d3dd")+Pg([(a+24,b-4),(a+216,b-4),(a+232,b),(a+216,b+4),(a+24,b+4)],"#dfe3e7")+T(a+120,b+16,"Ansicht von der Seite",z=3.4)
    return o
sheet("fork","Fleischgabel","1.4301: Vierkantrohr 35 x 35 x 2, Rundstahl D8",2,scale="1:1",svg=fork(),note="Zinkenspitzen schlank anschleifen. Eine Gabel wird auf dem Spieß umgedreht montiert, damit beide Spitzen zueinander zeigen. Klemmung mit Schraube M8.")
def small():
    o=""; y=40
    for x,l,h,q in ((40,52,26,"6 Stück"),(120,27,8,"2 Stück, links")): o+=Re(x,y,l,18,"#dfe3e7")+Ci(x+h,y+9,2.15,RD)+HD(x,x+l,y-6,str(l),y-1,y-1)+HD(x,x+h,y+26,str(h),y+19,y+12)+VD(y,y+18,x+l+8,"18",x+l+1,x+l+1)+T(x+l/2,y+36,q,z=3)
    o+=Re(180,y,19,18,"#dfe3e7")+HD(180,199,y-6,"19",y-1,y-1)+T(190,y+36,"2 Stück, rechts anschweißen",z=3)+T(110,y+46,"Haltestreifen Strahler, VA 1,5 mm, Loch Ø4,3",z=3.6,b='font-weight="bold"')
    x=250; o+=Re(x,y+12,64,5,"#dfe3e7")+"".join(Re(x+q-3,y-14,6,46,"#c9d3dd",.3) for q in (7,57))+HD(x+7,x+57,y-20,"50",y-15,y-15)+HD(x,x+64,y+40,"64",y+18,y+18)+T(x+32,y+50,"Rückenbügel (2x): Flach 64 x 10 x 5",z=3.4,b='font-weight="bold"')+T(x+32,y+55,"mit zwei Gewindestangen M6 x 150, Löcher Ø6,4 (gekürzt gezeichnet)",z=2.8)
    y=120; o+=T(110,y-8,"Distanzhülsen",z=3.6,b='font-weight="bold"')
    for i,(q,da,di,l,n) in enumerate(((10,"10","4,5",22,"Hitzeschutzblech Dach (Stahl)"),(4,"14","6,4",12,"Motorhalter, Wandseite"),(4,"14","6,4",14,"Motorhalter, Motorseite"),(2,"10","4,3",12,"Hitzeschutz Motor, vorne"),(4,"7","4,3",6,"Scheibe der Lampe"))):
        d=float(da); yy=y+i*17; o+=Re(40,yy,l,d,"#dfe3e7")+CL(36,yy+d/2,44+l,yy+d/2)+T(72,yy+d/2+1,f"{q}x  Ø{da} außen, Ø{di} innen, {l} lang: {n}","start",z=3.1)
    a,b=230,140; o+=Re(a,b-7,96,14,"#dfe3e7")+CL(a-5,b,a+101,b)+HD(a,a+96,b+16,"96",b+8,b+8)+VD(b-7,b+7,a-10,"Ø14",a-1,a-1)+T(a+48,b+27,"Motorwelle, Rundstahl D14 (vorläufig)",z=3.6,b='font-weight="bold"')+T(a+48,b+33,"Länge und Passfeder erst nach dem Messen des Motors",z=2.9)
    return o
sheet("small","Kleinteile","siehe Zeichnung","siehe Zeichnung",scale="1:1",svg=small(),note="Haltestreifen erst fertigen, wenn die Strahler gemessen sind. Verlängerungsmuttern der Füße oben 90° auf 10 mm senken.")
def vents(X,Y,s,SL): # dimensions of the side vents, turned parallel to the slope: u along it from the lower corner, v away from it
    g=math.hypot(190,230); su,cu=190/g,230/g; loc=lambda x,y:(-(570-x)*su-(y-300)*cu,(570-x)*cu-(y-300)*su)
    q=sorted((loc(*z[:2])+loc(*z[2:4]) for z in SL),key=lambda t:t[1]); assert len(q)==12
    for a,b in zip(q,q[1:]): assert abs(b[1]-a[1]-14)<.03 and abs(a[0]-b[0]-11.57)<.03,(a,b)
    a,b,c,d=q[0],q[1],q[-2],q[-1]; assert abs(a[1]-100)<.03 and abs(a[0]+230)<.03 and abs(a[0]-a[2]-84)<.03 and abs(a[1]-a[3])<.03
    t=lambda z:z*s
    i=HD(t(a[0]),0,t(72),"230",t(97),1)+HD(t(a[2]),t(a[0]),t(72),"84",t(97),t(97))+VD(0,t(a[1]),t(-190),"100",None,t(a[0])+1)
    i+=VD(t(a[3]),t(b[3]),t(-352),"14",t(a[2])-1,t(b[2])-1)+HD(t(d[0]),t(c[0]),t(d[1]+40),"11,6",t(d[1])+1,t(c[1])+1)
    return f'<g transform="translate({X(570):.2f} {Y(300):.2f}) rotate({math.degrees(math.atan2(230,190)):.2f})">{i}</g>'
sheet("cover","Deckel links (abnehmbar)",AL,1,"Side left","Ansicht von innen, vorne = links. 12 Schlitze, 6 mm breit, Enden R3, parallel zur Schräge. Blaue Maße: Mittellinien und Mittelpunkte der Enden, ab der Schräge und ihrer unteren Ecke. "+VOR+"Ø5,5 (Schrauben) und Ø4,9 (Nieten) gehören zu den Klappgriffen, erst am echten Griff prüfen.","side_left.dxf",extra=vents)
NR={s[0]:i+1 for i,s in enumerate(S)}
def html():
    o=""
    for i,(k,t,mat,q,sn,sv,note,lg,dxf) in enumerate(S): o+=f'<section class="a3"><svg viewBox="0 0 {VW} {VH}" font-family="Helvetica,Arial">{sv}</svg><div class="info"><div class="notes">{f"<p>{lg}</p>" if lg else ""}<p>{note}</p>{f"<p class=g>{ORD}</p>" if dxf or k=="hshield" else ""}</div><table class="tb"><tr><td colspan="3"><span>Bauteil</span><b>{t}</b></td><td><span>Blatt</span><b>Z{i+1} / {len(S)}</b></td></tr><tr><td><span>Werkstoff</span>{mat}</td><td><span>Anzahl</span>{q}</td><td><span>Maßstab</span>{sn}</td><td><span>DXF</span>{dxf or "-"}</td></tr><tr><td colspan="4"><span>Spanferkelgrill, Stand 28.12.2026. Alle Maße in mm. Maßstab gilt für A3 bei 100 % Druckgröße.</span></td></tr></table></div></section>'
    return o
CSS='@page a3{size:A3 landscape;margin:10mm 12mm 14mm}.a3{page:a3;break-before:page;height:270mm;display:flex;flex-direction:column}.a3 svg{width:396mm;height:214mm;display:block}.info{display:flex;gap:8mm;margin-top:auto;align-items:flex-end}.notes{flex:1;font-size:10pt}.notes p{margin:1mm 0}.g{color:#666;font-size:8.5pt}.v{color:#c0260a}table.tb{width:190mm;margin:0;border:1.5px solid #111;font-size:9.5pt}.tb td{border:1px solid #111;padding:1.3mm 2mm}.tb span{display:block;font-size:7pt;color:#666}.tb b{font-size:12pt}'
if __name__=="__main__":
    open(D+"guide/a3.html","w").write(f'<!DOCTYPE html><meta charset="utf-8"><style>*{{box-sizing:border-box}}body{{margin:0;font:10pt Helvetica}}table{{border-collapse:collapse}}{CSS}</style><section>Test A4</section>'+html()); print(len(S),"sheets")
