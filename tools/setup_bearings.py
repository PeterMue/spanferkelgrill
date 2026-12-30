# German setup sheet for the cast iron spit bearings: writes tools/work/guide/bearings.html, run.sh prints it to cam/Einrichteblatt_Gusslager.pdf
import re,os,math
import draw_de as Z
from draw_de import Ln,Re,Ci,HD,VD,LD,CL,T,Pg,ROOT,RD,BL
def nc(n):
    X,Y,Zz,F,S,t,pos=[],[],[],[],0,0,None
    for l in open(f"{ROOT}cam/{n}.ngc"):
        l=re.sub(r"\(.*?\)","",l)
        if "G53" in l: continue
        for a,b in re.findall(r"([XYZFST])(-?[\d.]+)",l):
            v=float(b)
            if a=="S": S=v
            elif a=="T": t=int(v)
            else: {"X":X,"Y":Y,"Z":Zz,"F":F}[a].append(v)
    return dict(T=t,S=int(S),F=int(max(F)),x=max(map(abs,X)),y=max(map(abs,Y)),z=min(Zz))
N={n:nc(n) for n in (1001,1002,1003)}; R={27:4,10:2}; assert [N[n]["T"] for n in N]==[27,27,10]
RX=math.ceil(max(v["x"]+R[v["T"]] for v in N.values())); RY=math.ceil(max(v["y"]+R[v["T"]] for v in N.values())); ZM=min(v["z"] for v in N.values()); assert RX<=52 and RY<=37 and ZM>=-.51
de=lambda v:f"{v:g}".replace(".",",")
def flange(ox,oy,k=1,c="#111",fill="none",dash=""):
    p=[(8.46,18.12),(29.81,8.16)]; q=lambda x,y:f"{ox+x*k:.2f} {oy-y*k:.2f}"
    d=f"M{q(8.46,18.12)}L{q(29.81,8.16)}A{9*k} {9*k} 0 0 1 {q(29.81,-8.16)}L{q(8.46,-18.12)}A{20*k} {20*k} 0 0 1 {q(-8.46,-18.12)}L{q(-29.81,-8.16)}A{9*k} {9*k} 0 0 1 {q(-29.81,8.16)}L{q(-8.46,18.12)}A{20*k} {20*k} 0 0 1 {q(8.46,18.12)}Z"
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width=".4"'+(f' stroke-dasharray="{dash}"' if dash else "")+"/>"
def svg(w,h,s): return f'<svg viewBox="0 0 {w} {h}" font-family="Helvetica,Arial" style="width:{w}mm;height:{h}mm;max-width:100%">{s}</svg>'
# blank, seen from below
o=30;u=16; A=Re(o,u,75,44.5,"#d9dde1")+CL(o-4,u+22.25,o+79,u+22.25)+"".join(Ci(o+37.5+x,u+22.25,2.5,RD,.4) for x in (-26,26))+HD(o,o+75,u-6,"75",u-1,u-1)+VD(u,u+44.5,o-9,"ca. 44,5",o-1,o-1)+HD(o+11.5,o+63.5,u+51,"52",u+26,u+26)+HD(o,o+11.5,u+51,"11,5",u+45,u+26)+VD(u+22.25,u+44.5,o+85,"mittig",o+76,o+76)+LD(o+65,u+20.5,o+88,u+6,"2x Ø5, 14 tief, M6 mind. 10 tief")
fig1=svg(170,72,A)
# stack, section
ox,z0=88,27; X=lambda x:ox+x; Y=lambda z:z0-z
B=Re(X(-55),Y(0),110,30,"#e9edf2")+Re(X(-37.5),Y(21),75,21,"#cfd4d9")
prof=[(-35,0),(-35,8),(-15,8),(-15,18),(15,18),(15,8),(35,8),(35,0)]; B+=Pg([(X(a),Y(b)) for a,b in prof],"#9aa3ab",.3)
for x in (-26,26): B+=Re(X(x-3.3),Y(0),6.6,30,"#fff",.25)+Re(X(x-5.5),Y(-23.5),11,6.5,"#fff",.25)+Re(X(x-3),Y(6.5),6,30,"#c8952e",.25)+Re(X(x-5),Y(-23.5),10,6,"#c8952e",.25)
B+=Ln(X(-62),Y(0),X(72),Y(0),.35,RD,"3 1.2")+T(X(73),Y(0)+1,"Z0 = Oberseite Platte","start",0,RD,3)
B+=VD(Y(21),Y(0),X(-60),"max. 21",X(-38),None)
B+=VD(Y(0),Y(-23.5),X(0),"23,5",X(-20),X(-20))+LD(X(26),Y(5.5),X(58),Y(14),"Schraube max. 7 mm im Guss")+LD(X(8),Y(14),X(58),Y(20),"fertiges Teil")+LD(X(-26),Y(-27),X(-60),Y(-20),"M6 x 30, versenkt Ø11","end")
fig2=svg(196,60,B)
# top view with zero point
ox,oy=62,62; C=Re(ox-50,oy-52,100,12,"#7b858f",.3)+Re(ox-50,oy+40,100,12,"#7b858f",.3)+T(ox,oy-44.5,"feste Backe",z=2.8,c="#fff")+T(ox,oy+47.5,"bewegliche Backe",z=2.8,c="#fff")+Re(ox-55,oy-40,110,80,"#e9edf2")+Re(ox-37.5,oy-22.25,75,44.5,"#cfd4d9",.3)+flange(ox,oy,1,"#111","#aab2ba")+Ci(ox,oy,15)+Ci(ox,oy,10.1)
C+="".join(Ci(ox+x,oy,2.5,RD) for x in (-26,26))+Re(ox-RX,oy-RY,2*RX,2*RY,"none",.35,"2 1.5").replace('stroke="#111"',f'stroke="{RD}"')+T(ox,oy+RY-1.6,"Fräsbereich",c=RD,z=2.8)
C+=Ln(ox,oy,ox+22,oy,.7,"#d33")+T(ox+20,oy-1.5,"X",c="#d33",z=3.6,b='font-weight="bold"')+Ln(ox,oy,ox,oy-22,.7,"#2a9d3a")+T(ox+3,oy-19,"Y",c="#2a9d3a",z=3.6,b='font-weight="bold"')+Ci(ox,oy,1.1,"#111",.6)
C+=HD(ox-RX,ox+RX,oy-55,f"{2*RX} (± {RX})",oy-RY,oy-RY)+VD(oy-RY,oy+RY,ox+62,f"{2*RY} (± {RY})",ox+RX,ox+RX)+LD(ox,oy,ox+70,oy-26,"X0 / Y0: Mitte zwischen den Löchern")+T(ox+71,oy-20,"Lochreihe parallel zu X","start",z=2.7)
fig3=svg(196,116,C)
li=lambda a:"<ul class=c>"+"".join(f"<li>{x}</li>" for x in a)+"</ul>"
tab=lambda r:"<table><tr>"+"".join(f"<th>{x}</th>" for x in r[0])+"</tr>"+"".join("<tr>"+"".join(f"<td>{x}</td>" for x in q)+"</tr>" for q in r[1:])+"</table>"
head=lambda n,t,m:f'<h2><i>{n}</i>{t}<span>{m}</span></h2>'
nm={1001:("VHM-Schruppfräser Ø8","mind. 25 mm","alles schruppen, Flächen fertig","19 min"),1002:("VHM-Schruppfräser Ø8","mind. 25 mm","Zapfen, Bohrung, Flanschkontur","4 min"),1003:("VHM-Entgrater Ø4, 90°","mind. 18 mm","Fase 0,5 an der Bohrung","unter 1 min")}
H=f'''<!DOCTYPE html><html lang="de"><meta charset="utf-8"><title>Einrichteblatt Gusslager</title><style>
@page{{size:A4;margin:13mm 15mm 14mm;@bottom-left{{content:"Spanferkelgrill | Einrichteblatt Gusslager";font:7.5pt Helvetica;color:#777}}@bottom-right{{content:counter(page);font:7.5pt Helvetica;color:#777}}}}
*{{box-sizing:border-box}}body{{margin:0;font:9.6pt/1.42 Helvetica,Arial;color:#1c1c1c}}h1{{font-size:21pt;margin:0}}.sub{{color:#666;margin:1mm 0 4mm}}
section{{break-after:page}}section:last-child{{break-after:auto}}h2{{font-size:13pt;margin:5mm 0 2mm;display:flex;align-items:center;gap:3mm;break-after:avoid}}h2 i{{font-style:normal;background:#d9480f;color:#fff;border-radius:50%;width:7mm;height:7mm;display:grid;place-items:center;font-size:10.5pt}}h2 span{{margin-left:auto;font-size:9pt;font-weight:400;color:#666}}
table{{border-collapse:collapse;width:100%;margin:2mm 0;font-size:9pt}}th{{text-align:left;border-bottom:1.2px solid #222;padding:1.2mm 2mm 1.2mm 0}}td:last-child{{white-space:nowrap}}td{{border-bottom:.6px solid #ccc;padding:1.2mm 2mm 1.2mm 0;vertical-align:top}}
ul.c{{list-style:none;padding:0;margin:1.5mm 0}}ul.c li{{padding-left:6.5mm;position:relative;margin:1.1mm 0;break-inside:avoid}}ul.c li:before{{content:"";position:absolute;left:0;top:.7mm;width:3.3mm;height:3.3mm;border:.35mm solid #555}}
.w{{border:.4mm solid #d9480f;background:#fff3ed;padding:2.2mm 3mm;margin:3mm 0;break-inside:avoid}}svg{{display:block;margin:2mm auto}}p{{margin:1.5mm 0}}</style>
<section><h1>Einrichteblatt Gusslager</h1><p class="sub">Spießlager aus Grauguss, 2 Stück, Zeichnung Z{Z.NR["bearing"]}. Stand 29.12.2026. Beide Teile am 29.12.2026 auf der ZX45 gefräst, Maße innerhalb der Toleranz.</p>
{tab([["Schritt","Maschine","Was"],["1","Bandsäge","2 Rohlinge absägen"],["2","Kami (manuell)","Unterseite planen, 2 Gewinde M6 je Rohling"],["3","Kami oder ZX45","Opferplatte herstellen (nur einmal)"],["4","Werkbank","Rohling von hinten auf die Platte schrauben"],["5","ZX45 (CNC)","Einspannen, Nullpunkt, Programme 1001, 1002, 1003"],["6","Messplatz","Prüfen, abschrauben, entgraten; dann Schritt 4-6 mit Teil 2"]])}
<p><b>Bereitlegen:</b> Gussstab 20 x 43 roh (gemessen ca. 21,5 x 44,5), Aluplatte 30 mm ca. 110 x 80, 2 Zylinderschrauben M6 x 30, Bohrer 5,0 und 6,6, Zapfensenker Ø11, Gewindebohrer M6, Kegelsenker 90°, Messuhr, Messschieber, die echte 20-mm-Welle.</p>
{head(1,"Sägen","Bandsäge")}{li(["Zwei Stücke mit <b>75 mm</b> absägen, möglichst rechtwinklig. Unter 73 mm wird es für den 70 mm langen Flansch zu knapp."])}
{head(2,"Unterseite und Gewinde","Kami, Schraubstock")}{fig1}
{li(["Rohling so spannen, dass die bessere Seite oben liegt. Sie wird die Unterseite.","Planen, bis die Fläche ganz sauber ist. Danach ist das Stück <b>höchstens 21 mm</b> dick.","Mitte antasten. Zwei Löcher Ø5,0 bohren, Abstand <b>52 mm</b>, mittig in Länge und Breite, <b>14 mm tief</b> (nicht durch).","Löcher leicht ansenken, ausblasen, M6 mindestens 10 mm tief schneiden. Senkrecht ansetzen und Späne entfernen.","Unterseite entgraten: Sie muss satt aufliegen.","Empfohlen: Die Gusshaut oben abfräsen, das schont den 8-mm-Fräser. Dicke danach <b>mindestens 18,5 mm</b>."])}
<p>Richtwerte: Bohrer 5,0 HSS 1200 U/min, trocken. Planfräser mit Hartmetallplatten ca. 80-100 m/min, z. B. 550 U/min bei Ø50.</p></section>
<section>{head(3,"Opferplatte","Kami oder ZX45, einmalig")}
{li(["Alu 30 mm, ca. 110 x 80 mm, oben und unten parallel planen. Eine Längs- und eine Stirnkante als Anschlagkanten mitfräsen.","Zwei Löcher <b>Ø6,6</b> durchbohren, Abstand 52 mm, Lochreihe parallel zur Längskante.","Von unten Ø11 senken, bis unter dem Schraubenkopf genau <b>23,5 mm</b> stehen bleiben. Bei 30,0 mm Plattendicke sind das 6,5 mm Senktiefe, bei 29,5 mm nur 6,0 mm.","<b>Abstand Lochmitte zu beiden Anschlagkanten messen und notieren:</b> X ________ mm &nbsp; Y ________ mm. Damit findest du den Nullpunkt wieder, wenn das Teil die Löcher verdeckt."])}
{head(4,"Aufschrauben","Werkbank")}{fig2}
<div class="w"><b>Schraubenüberstand messen, bevor das Teil draufkommt:</b> Schrauben einstecken, sie dürfen oben <b>6 bis 7 mm</b> aus der Platte ragen. Der Flansch ist am Ende nur 8 mm dick. Bei mehr als 7 mm trifft der Fräser auf Stahl.</div>
{li(["Platte und Teil abwischen, kein Span dazwischen.","Schrauben handfest anziehen (ca. 6 Nm). Kein Spalt: Fühlerlehre 0,05 darf nirgends dazwischen.","Die Köpfe stehen unten nicht über."])}
</section><section>{head(5,"Einspannen und Nullpunkt","ZX45, CNC-Schraubstock")}{fig3}
{li(["Platte auf Parallelunterlagen spannen, Anschlagkante an die feste Backe, Stirnkante an einen Anschlag. Backen <b>mindestens 5 mm unter</b> der Plattenoberseite.",f"Kante mit der Messuhr prüfen, Lochreihe parallel zu X. Der Bereich ± {RX} mm in X und ± {RY} mm in Y muss über Z {de(ZM)} frei sein.","<b>X0/Y0</b> (G54): Mitte zwischen den Löchern, über die notierten Kantenmaße.","<b>Z0</b> (G54): Oberseite der Opferplatte neben dem Teil, nicht die Oberseite vom Guss."])}</section>
<section>{head("5","Programme","ZX45, trocken mit Absaugung")}
{tab([["Programm","Werkzeug","Ausspannlänge","U/min","mm/min","Aufgabe","Zeit"]]+[[f"<b>{n}</b>",f"T{N[n]['T']} {nm[n][0]}",nm[n][1],N[n]["S"],N[n]['F'],nm[n][2],nm[n][3]] for n in N])}
{li(["Längen von T27 und T10 in LinuxCNC vermessen. T27 ist eine neu vergebene Nummer.","Luftfahrt: Z0 vorübergehend 40 mm höher setzen und 1001 anfahren lassen. Lage zum Teil, Backen und Futter beobachten. <b>Danach Z0 zurücksetzen und kontrollieren.</b>","<b>1001</b> starten, Vorschub anfangs auf 50 %. Klingt es ruhig, auf 100 % gehen.","Fräser ansehen: Bei ausgebrochenen oder stumpfen Schneiden vor dem Schlichten wechseln und die Länge neu vermessen.","<b>1002</b> mit demselben Fräser schlichten, dann vor dem Weiterfahren Zapfen und Bohrung messen (Tabelle unten).","<b>1003</b> für die Fase.","Zwischen den Programmen absaugen, nicht ausblasen."])}
<div class="w"><b>Sofort stoppen</b> bei Kreischen, Funken oder wanderndem Teil. Gussstaub: absaugen, FFP2-Maske, Schutzbrille, Führungsbahnen abdecken und danach reinigen. Kein Kühlmittel, sonst gibt es Schleifpaste.</div>
{head(6,"Prüfen und fertigmachen","noch aufgeschraubt messen")}
{tab([["Maß","Soll","erlaubt","Teil 1","Teil 2"],["Bohrung","Ø20,2","20,1-20,3; Welle läuft leicht","",""],["Zapfen","Ø30","29,7-30,0","",""],["Zapfenhöhe","10","9,8-10,0","",""],["Flanschdicke","8","7,8-8,0","",""],["Flansch","70 x 40","± 0,3","",""],["Lochabstand","52","± 0,2","",""]])}
{li(["Die echte 20-mm-Welle durch die Bohrung stecken: Sie muss ohne Klemmen drehen. Klemmt sie, Teil aufgeschraubt lassen und 1002 noch einmal fahren.","Teil abschrauben, alle Kanten brechen.","Gewinde M6 vom Flansch her nachschneiden, beide Seiten leicht ansenken. Schraube M6 x 10 von Hand eindrehen.","Zapfen im Loch vom Blech probieren (Trennwand und rechte Seite). Klemmt er, das Loch im Blech auf 30,5 mm erweitern, nicht den Zapfen kürzen.","Staub abwaschen, sofort trocknen und mit Speiseöl einreiben, sonst rostet der Guss."])}
<p><b>Teil 2:</b> Dieselbe Platte wieder verwenden, die 0,5 mm tiefen Frässpuren stören nicht. Platte am Anschlag einlegen, X0/Y0 und Z0 trotzdem kurz prüfen.</p>
<p><b>Einbau:</b> Trennwand: Flansch auf der Motorseite. Rechte Seite: Flansch im Garraum. Je zwei Schrauben M6 x 10 von der anderen Blechseite.</p>
<p style="color:#666;font-size:8.5pt">Private, unerprobte Konstruktion. Nutzung auf eigene Gefahr. Schnittwerte sind Startwerte.</p></section></html>'''
open(Z.D+"guide/bearings.html","w").write(H); print("range",RX,RY,ZM,{n:(v["S"],v["F"]) for n,v in N.items()})
