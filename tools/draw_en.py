# English version of the dimension sheets: geometry from draw_de.py, texts translated here. Stops if a text has no translation.
import re
import draw_de as Z
VOR='<b class="v">PRELIMINARY:</b> '; AL="Aluminium 2 mm"
RN="Measure a GN container before drilling (body at most 507 mm long). Countersink the three holes at x = 79, 757.5 and 1456 mm from above for M8."
E={ # id: title, material, quantity, notes
"frL":("Left frame with bearing carrier","Steel angle 30 x 30 x 3, flat steel 60 x 4","1","Cut all five bars to outside length and mitre, tack them flat on a template, check the diagonals, weld. Grind bearing carrier and M8 studs flush on the outside. Check the 71 mm hole spacing on the purchased bearing. Weld four M5 nuts to the inside at the bottom, positions on the sheet Left cover (Ø5.5)."),
"frR":("Partition and right frame","Steel angle 30 x 30 x 3 / stainless angle 20 x 20 x 3","1 each","The drawing shows both frames seen from the right. The partition frame is the mirror image of the left frame: its contact face points to the chamber. Transfer the rivet holes from the panels after welding."),
"carrier":("Bearing carrier","Steel 4 mm","1","Weld flush into the left frame. "+VOR+"check the two Ø8 holes, 71 mm apart, on the purchased UFL004 bearing first."),
"railF":("Front rail (30 mm leg, from above)","Aluminium angle 50 x 30 x 3","1",RN+" The 50 mm leg sits at the front edge and points down."),
"railR":("Rear rail (30 mm leg, from above)","Aluminium angle 50 x 30 x 3","1",RN+" The 50 mm leg sits at the rear edge and points down."),
"bottom":("Bottom sheet, motor compartment",AL,"1","12 slots, 6 mm wide, ends R3: the dimensions give the centres of the end radii. Mill with a 6 mm end mill in one pass. Screw on from below, keep the slots clear."),
"sidesh":("Side sheet, right",AL,"1","Rivet to the right frame from below."),
"part":("Partition",AL,"1","Seen from the right (chamber), front = left. "+VOR+"the 60 mm window and the four Ø4.3 holes belong to the lamp."),
"sideR":("Right side panel",AL,"1","Seen from outside, front = left. "+VOR+"Ø5.5 and Ø4.9 belong to the folding handles, check on a real handle first."),
"rear":("Rear panel",AL,"1","Seen from the front, motor compartment = left. "+VOR+"cable gland, earth stud and terminal box at the motor end."),
"burner":("Burner wall",AL,"1","Seen from the front, motor compartment = left. Four openings 272 x 217 mm, corners R41. Do not drill the 16 burner holes Ø4.5 to the dimensions, transfer them from the grille holes of the real reflectors."),
"angles":("Aluminium angles","Aluminium angle 20 x 20 x 2","6 pieces","Cut all ends square. Drill the holes through the panels during assembly, do not mark them beforehand."),
"bearing":("Spit bearing","Grey cast iron","2","Flange 40 x 70 mm, ends R9, sides R20. Bore 20.2 mm through: measure the shaft first, it must run freely. Right flange at most 8 mm, boss at the partition at most 10 mm."),
"shaft":("Drive shaft with socket","1.4301: round bar D20, square tube 35 x 35 x 2, disc from D30","1","Before cutting, check that the spit tube slides easily into the socket (deburr the inner weld seam). Align the socket concentrically with the shaft. Keyway or clamping to suit the purchased sprocket."),
"bracket":("Motor bracket",AL,"3 layers",VOR+"hold it against the real gearbox before drilling: four holes 6.6 mm (64.5 mm apart), 56 mm hole for the ring. Notch at the bottom for the motor flange. Rivet three layers together, 6 mm in total, with countersunk rivets. Fix the gearbox with four M6 x 16 screws. The slotted holes tension the chain (±6 mm)."),
"mshield":("Motor heat shield",AL,"1",VOR+"drill the four Ø6.4 holes only when the motor bracket fits the gearbox."),
"lamp":("Lamp plate",AL,"1",VOR+"the 68 mm cutout must fit the purchased lamp ring."),
"panel":("Control panel",AL,"1",VOR+"the controller opening 54 x 82 fits the measured controller (body 52 x 80), file the corners square. The two 3.5 holes are for M3. Cut both switch openings only when the switches are on hand. Open the 14 holes Ø4.1 for the M4 screws to 4.5 mm."),
"top":("Roof",AL,"1","Seen from above, front = bottom. Countersink only the ten Ø4.5 holes from above, 90° to 7.9 mm (M4). Do not countersink rivet holes."),
"hem":("Front hem",AL,"1","Seen from the front, motor compartment = left."),
"hshield":("Roof heat shield","Steel sheet 1 mm, not galvanised","1","Hang below the roof with ten 22 mm spacers. Front = bottom."),
"spit":("Spit tube","Square tube 30 x 30 x 2, 1.4301","1","Insert and weld the plug first, then drill the Ø6.4 cross hole through tube, plug and pin together. The plug protrudes 2 mm on the right."),
"pin":("Removable pin and plug","1.4301: round bars D20 and D30","1 each","Fit the outside of the plug to the inside of the spit tube (26 mm, measure first). A welded cross handle from D8 round bar can replace the Ø42 head."),
"fork":("Meat fork","1.4301: square tube 35 x 35 x 2, round bar D8","2","Grind the prong tips slender. Mount one fork the other way round on the spit, so that both tips point towards each other. Clamp with an M8 screw."),
"small":("Small parts","see drawing","see drawing","Countersink the upper end of the extension nuts of the feet, 90° to 10 mm."),
"cover":("Left cover (removable)",AL,"1","Seen from inside, front = left. 12 slots, 6 mm wide, ends R3, parallel to the slope. Blue dimensions: centre lines and centres of the end radii, from the sloped edge and its lower corner. "+VOR+"Ø5.5 (screws) and Ø4.9 (rivets) belong to the folding handles, check on a real handle first."),
}
X={"Ansicht von innen, vorne = links":"Seen from inside, front = left","Winkel 1:1":"Angle 1:1","Rote Punkte: Kernloch 3,3 mm, Gewinde M4":"Red dots: core hole 3.3 mm, M4 thread","(Lage siehe Blatt Deckel links)":"(positions on the sheet Left cover)","Trennwand, Stahl 30 x 30 x 3":"Partition, steel 30 x 30 x 3","Garraum rechts, VA 20 x 20 x 3":"Chamber right, stainless 20 x 20 x 3","Profil 1:1, Wandstärke 3":"Profile 1:1, wall thickness 3","Fußloch 90° gesenkt, 1:1":"Foot hole, 90° countersink, 1:1","Aluwinkel 20 x 20 x 2, 1:1":"Aluminium angle 20 x 20 x 2, 1:1",
"1  Außenwinkel Rückwand oben":"1  Outside angle, rear panel top","2  Außenwinkel Brennerwand unten":"2  Outside angle, burner wall bottom","3  Außenwinkel Brennerwand oben":"3  Outside angle, burner wall top","4  Dachwinkel hinten, innen":"4  Roof angle, rear, inside","5  Winkel Vorderblende, Garraum":"5  Front hem angle, chamber","6  Winkel Vorderblende, Motorraum":"6  Front hem angle, motor comp.",
"M6 (Kernloch 5)":"M6 (core hole 5)","Schnitt":"Section","45 Stecktiefe":"45 insertion depth","Scheibe 10 dick, Bohrung Ø20, rundum schweißen":"Disc 10 thick, bore Ø20, weld all round","Hülse von rechts":"Socket from the right","Lager UFL004":"Bearing UFL004","Kettenrad 46 Z":"Sprocket 46 T","Gusslager":"Cast iron bearing","Sitze auf der Welle, von links gemessen: 0-26 / 28-53 / 144-162":"Seats on the shaft, measured from the left: 0-26 / 28-53 / 144-162",
"Antrieb":"Drive end","Steckzapfen":"Removable pin","Lage der Löcher ab linkem Rohrende, 1:5":"Hole positions from the left tube end, 1:5","Querschnitt 1:1":"Cross section 1:1","Naht außen, bündig verschleifen":"Weld outside, grind flush","rechtes Ende mit Stopfen, Schnitt 1:1":"right end with plug, section 1:1","Ø6,4 quer":"Ø6.4 cross hole","Ø4,2 quer (Splint)":"Ø4.2 cross hole (lynch pin)","Stopfen, Schnitt":"Plug, section",
"Zinken Ø8":"Prong Ø8","Querstück Ø8, 2x 36,5":"Cross bar Ø8, 2x 36.5","Ø8,4, darüber Mutter M8 aufschweißen":"Ø8.4, weld an M8 nut on top","Ansicht von oben":"Seen from above","Ansicht von der Seite":"Seen from the side",
"Rückenbügel (2x): Flach 64 x 10 x 5":"Back clamp (2x): flat bar 64 x 10 x 5","mit zwei Gewindestangen M6 x 150, Löcher Ø6,4 (gekürzt gezeichnet)":"with two threaded rods M6 x 150, holes Ø6.4 (drawn shortened)","Distanzhülsen":"Spacers",
"10x  Ø10 außen, Ø4,5 innen, 22 lang: Hitzeschutzblech Dach (Stahl)":"10x  Ø10 outside, Ø4.5 inside, 22 long: roof heat shield (steel)","4x  Ø14 außen, Ø6,4 innen, 12 lang: Motorhalter, Wandseite":"4x  Ø14 outside, Ø6.4 inside, 12 long: motor bracket, wall side","4x  Ø14 außen, Ø6,4 innen, 20 lang: Motorhalter, Motorseite":"4x  Ø14 outside, Ø6.4 inside, 20 long: motor bracket, motor side","2x  Ø10 außen, Ø4,3 innen, 12 lang: Hitzeschutz Motor, vorne":"2x  Ø10 outside, Ø4.3 inside, 12 long: motor heat shield, front","4x  Ø7 außen, Ø4,3 innen, 6 lang: Scheibe der Lampe":"4x  Ø7 outside, Ø4.3 inside, 6 long: lamp window",
"Motorwelle, Rundstahl D14":"Motor stub shaft, round bar D14","Nut 5 mm; Gewinde M5 im rechten Ende für Scheibe und Schraube":"Keyway 5 mm; M5 thread in the right end for washer and screw"}
used=set(); num=lambda t:re.sub(r"(\d),(\d)",r"\1.\2",t)
def node(m):
    t=m[1]
    if t in X: used.add(t); return ">"+X[t]+"<"
    assert re.fullmatch(r"[\d.,°/Ø ABCDEFGHJK-]*",t),("no translation",t)
    return ">"+num(t)+"<"
S=[]
for k,t,mat,q,sn,sv,note,lg,dxf in Z.S:
    e=E.pop(k); S.append((k,e[0],e[1],e[2],num(sn),re.sub(r">([^<>]+)<",node,sv),e[3],num(lg).replace("durchgehend bei","through, at").replace("durchgehend","through"),dxf))
assert not E and used==set(X),(list(E),set(X)-used)
NR,CSS=Z.NR,Z.CSS
def html():
    a,b=Z.S,Z.ORD; Z.S,Z.ORD=S,"Red dimensions belong to holes, black ones to the outline. All from the lower left corner."
    try: o=Z.html()
    finally: Z.S,Z.ORD=a,b
    for p,q in (("<span>Bauteil</span>","<span>Part</span>"),("<span>Blatt</span>","<span>Sheet</span>"),("<span>Werkstoff</span>","<span>Material</span>"),("<span>Anzahl</span>","<span>Quantity</span>"),("<span>Maßstab</span>","<span>Scale</span>"),("Spanferkelgrill, Stand 30.12.2026. Alle Maße in mm. Maßstab gilt für A3 bei 100 % Druckgröße.","Suckling Pig Roaster, status 30 December 2026. All dimensions in mm. Scale applies to A3 printed at 100 %.")): assert o.count(p)==len(S),p; o=o.replace(p,q)
    return o
