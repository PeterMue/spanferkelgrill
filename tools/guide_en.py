import re,html,sys
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"; D=ROOT+"tools/work/guide/"; md=open(ROOT+"REQUIREMENTS.md").read()
sys.path.insert(0,ROOT+"tools"); import draw_en as Z
z=lambda *k: "Drawing "+", ".join(f"Z{n}" for n in sorted(Z.NR[i] for i in k))
def tables(sec):
    s=md[md.index("## "+sec):]; s=s[:s.index("\n## ",5)] if "\n## " in s[5:] else s; out=[]; cur=[]
    for l in s.split("\n")+[""]:
        if l.startswith("|"): cur.append([html.escape(c.strip()) for c in l.strip().strip("|").split("|")])
        elif cur: out.append([cur[0]]+cur[2:]); cur=[]
    return out
def tab(t,cls=""): return f'<table class="{cls}"><thead><tr>'+"".join(f"<th>{c}</th>" for c in t[0])+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in t[1:])+"</tbody></table>"
cut=tables("Cutting plan"); shop=tables("Shopping list")[0]
grp={}
for r in shop[1:]: grp.setdefault(r[3],[]).append(r[:3])
order=["now","with housing","with burner wall","after measuring the motor","after the trial run","with the lamp","before the trial run","last","-"]; assert set(grp)<=set(order),set(grp)
nm={"-":"Already in stock","now":"Buy now","with housing":"Buy with the housing","with burner wall":"Buy with the burner wall (after approval)","last":"Last, after consulting the gas specialist"}
shoph="".join(f"<h3>{nm.get(k,k[0].upper()+k[1:])}</h3>"+tab([["Item","Qty","Note"]]+grp[k],"shop") for k in order if k in grp)
def step(n,title,img,need,items,warn="",ref=""):
    return f'<section class="step"><header><b>{n}</b><h2>{title}</h2>{f"<i>{ref}</i>" if ref else ""}</header>'+(f'<img src="{img}.png">' if img else "")+f'<p class="need"><b>You need</b> {need}</p><ol>'+"".join(f"<li>{i}</li>" for i in items)+"</ol>"+(f'<div class="warn">{warn}</div>' if warn else "")+"</section>"
foot='''<svg viewBox="0 0 560 485" class="foot"><g stroke="#333" stroke-width="1.2"><path d="M111 40h51l18 18h-51v282h-18zM258 40h33v18h-51z" fill="#c9ced3"/>
<path d="M171 58h78v240h-78z" fill="#e2b04a"/><path d="M171 298h78v24h-78z" fill="#f0cf86"/><path d="M186 136h48v78h-48z" fill="#fff"/><path d="M162 40h96l-24 24v72h-48V64z" fill="#8d99a5"/><path d="M186 214h48v138h-48z" fill="#5f6b76"/><rect x="135" y="352" width="150" height="120" rx="10" fill="#222"/></g>
<g font-size="14" fill="#222"><text x="350" y="40">Rail 3 mm, countersunk</text><text x="350" y="102">Countersunk screw M8 x 16</text><text x="350" y="172">Extension nut M8 x 40, top end</text><text x="350" y="190">countersunk to 10 mm as well</text><text x="350" y="254">Stud of the foot, M8</text><text x="350" y="314">Jam nut M8 (4 mm)</text><text x="350" y="416">Foot D25 x 20 mm, rubber or TPU</text></g>
<g stroke="#d9480f" fill="none"><path d="M345 36L282 48M345 98L215 104M345 168L244 172M345 250L215 256M345 310L240 310M345 412L280 412"/></g></svg>'''
steps=[
step(1,"Weld the three frames","s1","steel angle 30 x 30 x 3, stainless angle 20 x 20 x 3, flat steel 60 x 4, 2 threaded rods M8",[
"Cut the mitres from the frame table. All three frames share the same outside dimensions.",
"Tack all frames flat on one template, compare both diagonals, then weld. The partition frame is the mirror image of the left frame.",
"Weld the bearing carrier flush into the left frame at 240-300 mm height. Trim its rear upper corner to the slope.",
"Weld two M8 studs into the carrier, 71 mm apart, and grind them flush on the outside.",
"Weld four M5 nuts to the inside of the lower left angle for the handle screws. Take the positions from the real handles.",
"Grind all outer faces flush. Keep separate discs and brushes for the stainless frame.",
"Prime and paint the two steel frames all round."],
"<b>Measure first:</b> bearing UFL004 and handles. Only 2 mm clearance remains between bearing and large sprocket: the bearing may be at most 26 mm high.",z("frL","frR","carrier")),
step(2,"Rails, feet and base","s2","2 rails 50 x 30 x 3, 6 screws M5, 6 sets of feet, bottom sheet, side sheet",[
"Check the GN containers first: the body may be at most 507 mm long. Only then cut and drill the rails.",
"Countersink the six foot holes from above: 90 degrees, 16 mm at the top.",
"Mount the feet as shown on the next page.",
"Screw the three frames to both rails with M5 screws and lock nuts. The 50 mm leg points down.",
"Check that the frames are square and the clear opening between the rails is 509.5 mm.",
"Fit the bottom sheet from below with eight M4 screws. Rivet the narrow side sheet below the right frame."],"",z("railF","railR","bottom","sidesh")),
'<section class="step detail"><h2>Detail: adjustable feet</h2>'+foot+'''<ol><li>Countersink the upper end of each extension nut: 90 degrees, 10 mm diameter. The screw head is about 4 mm high, the rail only 3 mm thick.</li><li>Fit the countersunk screw from above and tighten the extension nut. The head must sit flush.</li><li>Screw in the foot, set the height (about -4 / +5 mm) and lock it with the jam nut.</li></ol>
<h3>Printed TPU version</h3><p>Print <code>cad/print/tpu_foot.stl</code> as oriented, without supports, in firm TPU (about 95A) with at least 60 % infill. Print one as a test first.</p><ol><li>Press a hexagon bolt M8 x 35 into the pocket from below. The head sits about 3 mm deep.</li><li>Add washer and jam nut (4 mm) on top and tighten lightly. They carry the load; without them the bolt is pushed out downwards.</li><li>Add the second jam nut for locking, then fit the foot like a bought one.</li></ol></section>''',
step(3,"Panels","s3","partition, right side, rear panel, burner wall, outside angles 20 x 20 x 2, blind rivets 4 mm",[
"Drill the panels first (4.1 mm), then transfer the holes to the frames and angles during assembly.",
"Rivet the partition to the chamber side of its frame, so the chamber stays smooth.",
"Rivet on the right side panel. Leave out the rivets at 75 and 495 mm in the lower row, the handles go there.",
"Rivet the rear panel and its outside angle.",
"Rivet the burner wall with its two outside angles. The leg of the upper angle points towards the burners.",
"Leave the gap along the upper edge of the burner wall open: it is the hot gas vent.",
"Seal the joint between partition and bottom sheet with food-safe high-temperature silicone."],
"<b>Before cutting the burner wall:</b> hold a cardboard template of one opening against the real burner. It must sit exactly on the reflector rim.",z("part","sideR","rear","burner","angles")),
step(4,"Bearings, motor and chain","s4","drive shaft, UFL004, cast iron bearing, motor heat shield, motor bracket, sprockets 16 / 46, chain 06B-1",[
"Fit the cast iron bearing to the partition, flange on the motor side, with two M6 x 10 screws.",
"Fit the front screws of the motor heat shield and hang the sheet in with 12 mm spacers. It covers the bearing flange.",
"Put the UFL004 onto the two studs of the bearing carrier from the inside and tighten the nuts.",
"Push the drive shaft with its welded socket through the partition from the chamber side. Hold the large sprocket in place, slide the shaft through it and into the UFL004.",
"Align the shaft, then tighten the sprocket and the set screws of the bearing.",
"Screw the motor bracket to the partition with four M6 x 55 screws. The heat shield is clamped between the 12 and 20 mm spacers.",
"Mount motor and small sprocket, align both sprockets and lay on the chain (74 links).",
"Tension the chain with the slotted holes and turn it by hand for a full revolution."],
"<b>Check first:</b> fit the motor bracket to the real gearbox, then drill the holes in heat shield and partition.",z("bearing","shaft","bracket","mshield","small")),
step(5,"Light and electrics","s5","lamp, glass ceramic pane, lamp plate, controller, switches, terminal box, cable gland M20",[
"Clamp the glass pane behind the 60 mm window: four M4 x 35 screws, 6 mm sleeves, body washers, stove tape on both sides. Tighten only lightly.",
"Set the lamp plate between two nuts on the same screws, 19 mm behind the glass, and clip in the lamp ring.",
"Fit controller, main switch and light switch into the control panel.",
"Fit cable gland, terminal box and earth stud to the rear panel. Let the cable leave downwards as a drip loop.",
"Connect protective earth to all panels, the three frames, motor, controller, lamp plate and lamp ring. Remove paint under the contacts.",
"Route heat-resistant wires along the rear panel and bottom, away from chain, sprockets and partition."],
"<b>230 V:</b> there is no wiring diagram yet, it follows once the motor is here. Have a qualified electrician make or check the connection. Operate only through a 30 mA RCD.",z("part","lamp","panel","rear")),
'<section class="step detail inl"><h2>Detail: chamber light</h2><img src="light.png"><p>Seen from the motor compartment. The glass keeps fat and hot air away from the lamp, the ring stays tiltable. Cut the 68 mm opening only when the lamp ring is on the bench, and turn the ring so that its spring clips clear the frame.</p></section>',
step(6,"Burners and gas","s6","4 burners without grille, 16 screws M4 x 12 with lock nuts",[
"Take the wire grille off each burner.",
"Hold each burner from the rear centred on its opening, transfer the four grille holes to the burner wall and drill them 4.5 mm.",
"Fix it from the chamber side with four M4 screws, nuts behind the reflector rim. Tighten only lightly so that the reflector can expand.",
"Without the grille the ceramic plates are unprotected: do not touch them with meat, foil or tools.",
"Check that nothing touches valve, piezo or hose and that the rear side stays open.",
"Leave manifold, hoses and regulator to the gas specialist, including the leak test."],
"<b>Not cleared yet:</b> the manual allows space heating only. Get the answers from Güde and a gas specialist first.",z("burner")),
step(7,"Roof and heat shield","s7","roof, front hem, angles, steel sheet 1345 x 200 x 1, 10 screws M4 x 30",[
"Rivet the front hem to its angles, then the roof to frames and angles. No rivets are countersunk.",
"Countersink only the ten heat shield holes in the roof.",
"Hang the heat shield below the roof with 22 mm spacers, washers and all-metal lock nuts. The 7 mm holes allow for thermal expansion, so do not overtighten.",
"Check that the vent along the rear edge is clear."],"",z("top","hem","hshield","angles")),
step(8,"Spit","s8","square tubes 30 and 35 mm, round bars D20 / D30 / D8, second cast iron bearing",[
"Weld the turned plug into the right end of the spit tube.",
"Make fork collars from the 35 mm tube, weld on the 8 mm prongs and add M8 clamping screws.",
"Fit the second cast iron bearing to the right side panel, flange in the chamber.",
"Plug the spit into the drive socket, push the pin through the bearing, then fit cross bolt and lynch pin.",
"Turn the spit by hand: it must run freely.",
"To remove it: pull lynch pin, cross bolt and pin, slide the spit 45 mm to the right and lift it out."],"",z("spit","pin","fork","bearing","small")),
step(9,"Cover, handles and finish","s9","left cover, control panel, 25 screws M4, 4 folding handles, 4 GN containers",[
"Mill the 12 vent slots of the left cover: back it with scrap wood, clamp it with the sloped edge parallel to the table travel and cut each slot in one pass with a 6 mm end mill. Next slot: 14 mm across, 11.6 mm along.",
"Rivet the upper two holes of each handle to the side panels with 4.8 mm rivets.",
"Right side: screw the lower two holes through panel and frame with M5 screws and lock nuts.",
"Connect the flexible earth lead to the left cover, long enough to put the cover aside.",
"Fit the cover with eleven M4 screws and the four lower handle screws M5.",
"Screw on the control panel and hang in the four GN containers."],
"The cover is part of the chain guard. <b>Pull the mains plug before removing it</b> and never run the motor without it.",z("cover","sideR","panel")),
'<section class="step detail inl"><h2>Detail: folding handles</h2><img src="handle.png"><p>Upper row: rivets, 83 mm apart. Lower row: M5 screws into the frame, 67 mm apart. The rows are 39 mm apart. These are seller dimensions, so check a real handle before drilling. Carry the roaster cold and empty: no pig, no GN containers, no gas bottle.</p></section>']
check=["Burner use cleared by manufacturer and gas specialist","Gas system leak-tested by the specialist","Electrical connection checked by an electrician, RCD in place","Outdoors, on a level, non-combustible surface","Combustible materials at least 2 m away in radiation direction, 1.5 m on all other sides","Vent along the rear roof edge and ventilation slots clear","Chain runs freely, all covers fitted","Run without pig for about one hour, never unattended","Measure roof, burner wall, rails and motor compartment","Compare the temperature at motor and lamp with their permitted values; add a small fan if it is too hot","Check that all screws, burners and feet are still tight after cooling down"]
idx=tab([["Sheet","Part","Material","Quantity"]]+[[f"Z{k+1}",q[1],q[2],q[3]] for k,q in enumerate(Z.S)])
page=f'''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Suckling Pig Roaster - Build Guide</title><style>
@page{{size:A4;margin:16mm 16mm 18mm;@bottom-left{{content:"Suckling Pig Roaster | Build Guide";font:8pt Helvetica;color:#777}}@bottom-right{{content:counter(page);font:8pt Helvetica;color:#777}}}}@page:first{{margin:0;@bottom-left{{content:""}}@bottom-right{{content:""}}}}
*{{box-sizing:border-box}}body{{margin:0;font:10.3pt/1.45 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#222}}h1{{font-size:21pt;margin:0 0 5mm}}h2{{font-size:16pt;margin:0}}h3{{font-size:11.5pt;margin:5mm 0 1.5mm;break-after:avoid}}
.cover{{height:297mm;padding:0 20mm 16mm;display:flex;flex-direction:column;break-after:page}}.cover h1{{margin-top:14mm!important}}.cover h1{{font-size:38pt;line-height:1.05;margin:0}}.cover p{{font-size:13pt;color:#555;margin:5mm 0}}.cover img{{display:block;width:210mm;height:160mm;object-fit:cover;margin:0 -20mm;border-bottom:4mm solid #d9480f}}.views{{display:grid;grid-template-columns:1fr 1fr;gap:3mm 4mm;margin-top:4mm}}.views figure{{margin:0;break-inside:avoid}}.views img{{display:block;width:100%;height:46mm;object-fit:contain;background:#f4f5f6}}.views figcaption{{font-size:9pt;color:#555;margin-top:1mm}}.look{{display:block;width:100%;height:62mm;object-fit:contain;background:#f4f5f6}}.facts{{display:grid;grid-template-columns:1.35fr 1fr 1fr 1fr;gap:5mm;border-top:1px solid #bbb;padding-top:5mm;margin-top:auto}}.facts b{{display:block;font-size:13pt}}.facts span{{font-size:9pt;color:#666}}
.pg{{break-before:page}}.first{{break-before:auto}}.step{{break-before:page}}.step header{{display:flex;align-items:center;gap:4mm;margin-bottom:4mm}}.step header b{{background:#d9480f;color:#fff;width:12mm;height:12mm;border-radius:50%;display:grid;place-items:center;font-size:15pt;flex:none}}.step header i{{margin-left:auto;font-size:9pt;color:#777}}
.step img{{display:block;width:100%;height:92mm;object-fit:contain;margin:2mm 0 4mm;background:#f4f5f6}}.need{{background:#f4f5f6;padding:2.5mm 4mm;margin:0 0 3mm}}li{{margin-bottom:1.6mm}}ol,ul{{padding-left:6mm;margin:2mm 0}}
.warn{{border:1.5px solid #d9480f;background:#fff4ee;padding:3mm 4mm;margin:4mm 0;break-inside:avoid}}.step.inl{{break-before:auto;break-inside:avoid;margin-top:5mm;display:grid;grid-template-columns:1fr 1fr;column-gap:5mm}}.step.inl h2{{grid-column:1/3;font-size:12pt}}.step.inl img{{height:43mm;margin-bottom:0}}.foot{{width:100%;height:105mm;margin:4mm 0}}code{{font-size:9pt}}
table{{border-collapse:collapse;width:100%;font-size:8.8pt;margin:2mm 0 4mm}}th{{text-align:left;border-bottom:1.5px solid #222;padding:1.2mm 2mm}}td{{border-bottom:1px solid #ddd;padding:1.2mm 2mm;vertical-align:top}}tr{{break-inside:avoid}}.shop th:nth-child(1){{width:46%}}.shop th:nth-child(2){{width:15%}}
.check{{list-style:none;padding:0}}.check li{{padding-left:8mm;position:relative;margin-bottom:3mm}}.check li:before{{content:"";position:absolute;left:0;top:.6mm;width:4mm;height:4mm;border:1.3px solid #222}}{Z.CSS}.idx td{{padding:.9mm 2mm}}.step img[src='s5.png']{{height:80mm}}</style>
<div class="cover"><img src="render.jpg"><h1>Suckling Pig Roaster</h1><p>Build guide with dimension drawings</p><div class="facts"><div><b>1517 x 570 x 530</b><span>mm, L x D x H, plus feet</span></div><div><b>max. 20 kg</b><span>Pig weight</span></div><div><b>4 burners</b><span>18 kW max., LPG</span></div><div><b>4-5.9 rpm</b><span>Spit speed</span></div></div><p style="font-size:9pt;margin:6mm 0 0">Status: 30 December 2026. Design stage, not built or tested yet.</p></div>
<div class="first"><h1>Before you start</h1><div class="warn"><b>Two things are still open.</b> The burners are sold for space heating only, so their use in a roaster needs clearance. Flange bearing, switches, handles and lamp are drawn with assumed or seller dimensions, and the motor bracket has not been tried on the gearbox. This concerns the sheets marked PRELIMINARY: measure the real part before cutting anything that depends on it.<br><b>Use at your own risk.</b> This is a private, untested design. The author accepts no liability for errors in the design or for damage and injuries from building or using it.</div>
<h3>What can be built when</h3>{tab([["Part","Can start","Waiting for"],["Spit, forks, cast iron bearings","now","material"],["Partition and right frame","now","steel stock approx. 4.2 m for both steel frames; stainless angle"],["Left frame with bearing carrier","after measuring","UFL004 bearing, handles"],["Rails","now","check the GN containers: body at most 507 mm long"],["Motor bracket, lamp plate, control panel","after measuring","gearbox, lamp ring, switches"],["Burner wall","after the cardboard template","clearance and real burners"]])}
<h3>Files that belong to this guide</h3><ul><li>Dimension drawings Z1 to Z{len(Z.S)}: in the appendix, A3 format</li><li><code>drawings/*.dxf</code>: flat parts 1:1 in mm</li><li><code>cad/spanferkelgrill_v2.f3d</code>: Fusion model</li><li><code>cad/print/tpu_foot.stl</code>: printable foot</li></ul>
<h3>General rules</h3><ul><li>No galvanised parts in the hot area or in contact with food.</li><li>Rivet holes 4.1 mm. M4 core holes 3.3 mm in the frames, 4.5 mm clearance holes in the sheets.</li><li>Stainless rivets in the hot area, aluminium rivets are fine in the cool area.</li><li>Deburr all edges and remove chips before riveting.</li></ul></div>
<div class="pg"><h1>Views</h1><p>With a pig on the spit. CAD model, piglet simplified.</p><img class="look" src="cover.png"><div class="views"><figure><img src="view_fr.png"><figcaption>Front right</figcaption></figure><figure><img src="view_rr.png"><figcaption>Rear right, burner side</figcaption></figure><figure><img src="view_rl.png"><figcaption>Rear left</figcaption></figure><figure><img src="view_front.png"><figcaption>Front</figcaption></figure><figure><img src="view_left.png"><figcaption>Left, motor end</figcaption></figure><figure><img src="view_top.png"><figcaption>Top</figcaption></figure></div></div>
<div class="pg"><h1>Cutting plan</h1><h3>Aluminium sheet 2 mm, two sheets 2000 x 1000 mm</h3>{tab(cut[0])}<p>Sheet A uses 985 of 1000 mm in width, so cut precisely.</p><h3>Aluminium angle 20 x 20 x 2, five bars of 2 m</h3>{tab(cut[1])}{tab(cut[2])}<h3>Welded frames, three pieces</h3>{tab(cut[3])}</div>
{"".join(steps)}
<div class="pg"><h1>Trial run checklist</h1><ul class="check">{"".join(f"<li>{c}</li>" for c in check)}</ul><h3>Measured temperatures</h3>{tab([["Place","after 15 min","after 30 min","after 60 min"]]+[[p,"","",""] for p in ("Roof, centre","Burner wall","Rail, chamber","Partition, motor side","Air at the motor","Air at the lamp")])}<h3>In use</h3><ul><li>Hold the burner control for 15-20 seconds after ignition.</li><li>Run the motor at 70-100 %, not slower under load.</li><li>Keeping sauce warm on the roof: at most 5 kg, near the partition or right frame. Keep the vent clear.</li><li>Wipe the cast iron bearings with cooking oil after cleaning.</li></ul></div>
<div class="pg"><h1>Shopping list</h1>{shoph}</div>
<div class="pg idx"><h1>Appendix: dimension drawings</h1><p>The following sheets are A3 landscape. Print at 100 %, not "fit to page", so that the scale is correct. Always use the written dimensions for marking out.</p>{idx}</div>{Z.html()}</html>'''
open(D+"guide_en.html","w").write(page); print("EN sheets",len(Z.S))
