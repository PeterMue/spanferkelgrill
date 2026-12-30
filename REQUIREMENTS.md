# Spanferkelgrill (Suckling Pig Roaster) – Requirements

As of: 2026-12-28. Open items are marked "TBD".

## Key data

| Topic | Value |
|---|---|
| Max. pig weight | 20 kg (max. approx. 20 guests); structure calculated with 40 kg as reserve |
| Max. pig length | About the same as the rented roaster; follows from the burner row (4 burners) |
| Fuel | LPG (propane/butane), 4 infrared burners, already available, see below |
| Drive | Worm gear motor with speed controller, already purchased, see below |
| Spit | To be built: stainless square tube 30 x 30 x 2 mm, 1275 mm long, see "Spit and drive" |
| Material | Several 2 mm aluminium sheets, 1 x 2 m, in stock and preferred. Alloy unknown, but a bending test showed no cracks. No other material in stock, everything else must be bought. Avoid unnecessary purchases |
| Fabrication | Own workshop, see below. No aluminium welding; riveting is possible |
| Mobility | Tabletop unit, no stand or wheels |
| Lid/hood | TBD |

## Existing components

Burners (4x Güde GHS 4200 PIEZO) and gear motor (POTYYH M120A-502): data, restrictions and links are in [docs/components.md](docs/components.md).

## Workshop

- CNC mill ZX45 (LinuxCNC), configured travel X 400 / Y 210 / Z 400 mm ([config](https://github.com/PeterMue/ZX45-LinuxCNC/tree/feature/migration-2.8-buster))
- Manual mill Kami ZX7550C
- Lathe WM360Ax1000
- DC TIG welder (no aluminium)
- Pillar drill
- DoAll V1618-0 HS (large)
- Circular saw with guide rail
- Pneumatic rivet gun, various hand tools
- No sheet metal bending possible

## Reference: last rented roaster

The rented roaster served as inspiration, not as an exact template. The photos are not part of this repository.

- Keep: TBD
- Improve: TBD

### Dimensions (read from folding-rule photos, approx. ±1-2 cm due to parallax)

| Dimension | Approx. value |
|---|---|
| Overall length | 148 cm (zero point not visible in photo; to be confirmed) |
| Depth at base | 57 cm |
| Depth at top | 38 cm |
| Height at front | 53 cm |
| Height of vertical rear section, below the slope | 30 cm (to be confirmed) |
| Width of motor/control compartment (left) | 14 cm |
| Resulting cooking chamber length | 134 cm |
| Front opening height, above tray lip | 39 cm |

### Construction (as seen in photos)

- Stainless-looking sheet metal housing, tabletop unit, open front, no lid visible.
- Heat: 4 gas infrared burners in a row in the sloped upper rear wall, i.e. heat comes from behind/above and not from below the pig.
- Burner nameplate (one burner photographed): HPV Heizstrahler 4200 ZP, 4.3 kW, propane/butane, 50 mbar, 330 g/h, piezo ignition, for outdoor or well-ventilated use only.
- If all 4 burners are identical: 17.2 kW and about 1.3 kg gas/h in total.
- The photographed burner has its own valve and piezo igniter (others presumably the same); ignition electrode and flame sensor-type probe at each burner; shared copper gas line, regulator with gauge.
- Spit: square tube with welded round shaft ends and threaded holes; bolted-on triangular wire brackets.
- Spit is driven from the left compartment and supported in the right side wall.
- Controls: rotary knob, 3-position switch (I-0-II), one further switch/button; functions not labelled.
- Drip tray at the bottom, seemingly removable to the front.

## Decisions

- Project documentation is written in English.
- Second reduction stage by chain, 16:46 teeth: motor runs at 70-100 %, spit turns at approx. 4-5.9 rpm.
- Burners measured 2026-12-30: reflector 290 x 235 mm, corner radius approx. 50 mm, rim 9 mm wide and 3.5 mm thick, depth approx. 98 mm, gas thread 30 mm and copper tube approx. 10 mm beyond the rim. Grille holes in the rim: 70 mm from the short edges, approx. 4 mm from the long edges (from a photo), hole diameter still to be checked. Lug: 5 mm thick, hole 8 mm, centre 48.75 mm above the rim plane, 13.5 mm from its front edge, height 61 mm (not used). Gas thread: 12.95 mm outside diameter, fits G 1/4, probably left-hand.
- No bent parts: flat panels riveted to angle profiles.
- Three welded frames with identical outside dimensions and mitred corners (motor compartment: two of plain steel angle 30 x 30 x 3 from stock; chamber right: stainless angle 20 x 20 x 3): left end of the motor compartment, motor side of the partition (mirrored, so the chamber side stays smooth) and right side. They are joined by the two large bottom rails and clad with the aluminium panels.
- Motor measured 2026-12-30: bore 14 mm with 5 mm keyway, sleeve 63 mm long, 219 mm from bore centre to fan grille, four M6 threads (12 mm deep) 64.5 mm apart around the bore. The raised ring around the bore (approx. D55) and the gearbox outline (40 mm to one side, 57 mm to the other) are read from photos: check the bracket against the real gearbox before drilling. The motor hangs vertically, offset to the front, with 26 mm of air below the fan.
- Decision (2026-12-30): the burners are used at the builder's own risk. Güde and a gas specialist have not confirmed this use. The burner wall now only waits for the remaining burner measurements.
- Minimise purchases, use aluminium from stock wherever possible.

## Design proposals (not yet confirmed)

- Housing including burner wall in 2 mm aluminium, flat panels riveted to the three welded frames and to aluminium angles 20 x 20 x 2. The right frame also closes the front edge of the right side panel. Open bottom with two 50 x 30 x 3 angle rails (30 mm leg horizontal, 50 mm leg pointing down) on six adjustable M8 feet.
- Steel only where needed: spit, forks and shafts; heat shield below the roof above the burners (approx. 1345 x 200 mm); steel or stainless rivets/screws in the hot area. No galvanised parts in the hot area or in food contact.
- Air gap around the burner heads, vent openings at the highest point, slotted holes for thermal expansion (approx. 3 mm over 1.35 m at 100 K).
- Feet: M8 countersunk screws from above, flush with the rail, hold M8 x 40 extension nuts hidden behind the 50 mm rail leg. Feet D25 x 20 mm with M8 stud (bought rubber buffer or printed in TPU) screw into the nuts from below, locked with a jam nut. Adjustment approx. -4 / +5 mm.
- The rail is only 3 mm thick, the screw head approx. 4 mm: countersink the upper end of each extension nut too (90 degrees, 10 mm diameter), otherwise the head neither sits flush nor clamps.
- Printed version: `cad/print/tpu_foot.stl` (D25 x 14.4 mm, already in print orientation, hex pocket up, no supports). Hexagon bolt M8 x 35 from below into the pocket (head recessed approx. 3 mm), washer and jam nut on top: they carry the load and bring the foot to the modelled 20 mm. Without them the bolt is pushed out downwards.
- Material of the feet: check the rail temperature in the trial run before relying on TPU or rubber; both must resist hot fat.
- Drip tray: 4 stainless GN 1/1-40 containers hang by their rims between the rails (clear opening 509.5 mm). The rim sits about 1 mm (its thickness) above the rail. Measured on the real containers (2026-12-30): rim 530 x 325 mm, body 505 x 300 mm. This leaves 4.5 mm play in total between the rails (rim support approx. 10 mm per side) and, with four containers side by side, 8 mm in total between bottom sheet and side sheet (1283 mm opening, rim support approx. 8.5 mm per side).
- Bottom sheet (194 x 507.5 mm) closes the motor compartment and runs under the partition up to the first container, whose rim rests on it. It is screwed from below to the left and partition frames. On the right a flat side sheet (36 x 507.5 mm) is riveted from below to the frame. Both are flush with the rails.
- Seal the joint between partition and bottom sheet with food-safe high-temperature silicone, so no fat runs into the motor compartment.
- Leave an open gap along the upper edge of the burner wall as hot gas vent; the joint is not 90 degrees, so both panel edges get a stiffening angle instead of a common one. The roof angle sits inside the chamber, between the partition and right frames (none in the motor compartment), with its leg towards the front so that the vent stays clear; the heat shield hangs 22 mm below the roof to clear it.
- Usable roof area is flush: M4 countersunk screws for the heat shield, normal blind rivets along the edges and frames (an M5 head is too high for the 2 mm sheet). 7 mm holes with washers in the heat shield allow for thermal expansion, so do not overtighten.
- The roof may be used to keep sauce warm (estimated 60-130 °C, not measured). Max. approx. 5 kg, near the partition or right frame, keep the vent at the rear edge clear.
- Motor heat shield: bare 2 mm aluminium sheet (500 x 340 mm, one corner cut off) on the motor side of the partition with a 12 mm air gap, open at the top and bottom. Clamped between the split spacers of the motor bracket plus two M4 screws at the front. Assembly order: partition bearing, then this sheet (it covers the bearing flange), then the shaft from the chamber side through the 30 mm opening. No ceramic fibre mat (fibre dust, soaks up fat).
- Keep the ventilation slots clear.
- Chamber light (preliminary): Paulmann LED GU10 in a round tiltable recessed ring, in the motor compartment behind a 60 mm window at the upper front of the partition, as far forward as the frame allows.
- Light window: glass ceramic pane 100 x 100 x 4 mm (no normal glass) behind the window, clamped with four M4 screws and body washers D20 along its upper and lower edge, 6 mm sleeves next to the glass so the washers sit flat.
- Lamp plate (112 x 124 mm, 68 mm cutout) on the same screws, set between two nuts, 19 mm behind the glass. The ring is held by its own spring clips as in a ceiling and stays tiltable.
- Motor controller and both switches sit 150 mm lower in the control panel to make room. Controller opening 54 x 82 mm (body 52 x 80 mm) and two holes 3.5 mm for M3 screws, 90 mm apart, centred on the opening. The switch openings are still assumed.
- Glass: thin stove sealing tape on both sides, tighten only lightly. Check the permitted ambient temperature of the lamp against the trial run. Protective earth on all metal parts, supply through an RCD, connection checked by a qualified electrician.
- Left side panel is a removable cover for access to the electrics: 11 screws M4 into threads in the left frame plus the four lower handle screws M5. No rivets and no cable entry in it. Flexible green/yellow lead from the cover to the earth stud, long enough to put the cover aside.
- Always pull the mains plug before removing the cover; it is also part of the chain guard.
- Bearing carrier: flat steel 60 x 4 mm, 510 mm long, welded flush into the left frame at z = 240-300 mm (rear upper corner trimmed to the slope angle). It carries the UFL004 on two welded M8 studs (ground flush outside), so shaft and chain stay in place without the cover. The bearing moves 4 mm inwards, 2 mm clearance remains to the large sprocket.
- Carrying handles (preliminary): four folding chest handles (base 100 x 57 mm, set of 4), two per side, low on the side panels, centres 80 mm from the front and rear edges (`handle_y` in the model). Further out, the upper rivets would hit the upright frame legs. Upper two holes riveted to the panel, lower two screwed M5 through panel and bottom frame angle. Left side: weld M5 nuts to the inside of the angle, they are not reachable with the cover closed. They replace one frame rivet each on the right panel (y = 145 and 425 mm).
- Handle dimensions from the seller picture: holes 83 mm apart in the upper row, 67 mm in the lower row, rows 39 mm apart, bail reaches 46 mm below the hinge; stated capacity 50 kg (not said whether per handle). Thickness, rod and hole diameter are assumed. Check on the real handles before drilling. Carry cold only, without pig, GN containers and gas bottle.
- Mains connection (preliminary): M20 cable gland low in the rear panel of the motor compartment, closed terminal box 80 x 80 x 40 mm and M6 earth stud above it on the inside of the rear panel. All reachable after removing the left cover.
- Protective earth to panels, all three frames, motor, controller, lamp plate and lamp ring. Remove paint under the contact points. Wiring diagram and final connection by a qualified electrician.
- Keep cables away from chain, sprockets and partition; fix them along the rear panel and the bottom, not on the removable cover.
- The 6 uF capacitance is a data sheet value of the motor; no separate purchase planned. The seller lists motor and speed controller as contents. No separate capacitor was in the delivery.
- Trial run without pig, measuring temperatures of roof, burner wall and motor compartment. Compare the air temperature at the motor after about one hour with its rating plate; add a small fan if it is too hot.
- Mount the heating heads with valve and flame failure device, without the wire grille, removable from the burner wall; rear side open for cooling and combustion air.

## Open safety issues

- Using the burners in a roaster is outside the manufacturer's intended use. Clarify with Güde and a gas specialist before building the burner wall.
- Model currently tilts the burners approx. 40 degrees downwards from vertical. Check against the bracket stop of the real unit.
- Common gas supply for 4 burners (manifold, hoses, regulator) to be specified and leak-tested by a gas specialist.

## Cutting plan (2 sheets of 2000 x 1000 mm, flat parts, 3 mm kerf)

| Sheet | Parts (mm) |
|---|---|
| A | Top 1517 x 380, rear 1517 x 300, burner wall 1517 x 298.3, control panel 160 x 480 |
| B | 2 sides + partition 570 x 530 each (cut slope afterwards), front hem 1517 x 52, bottom sheet 194 x 507.5, side sheet 36 x 507.5, 3 x motor bracket layer 162 x 99, motor heat shield 500 x 340, lamp plate 112 x 124 |

Sheet A uses 985 of 1000 mm in width, so cut precisely.
The remainder of sheet B next to and above the front hem is enough for the small parts.

Aluminium angles 20 x 20 x 2, 5 bars of 2 m:

| Bars | Cuts (mm) |
|---|---|
| 1 | 1517 + 94 |
| 2 | 1517 |
| 2 | 1333 |

| Length | Qty | Use |
|---|---|---|
| 1517 | 3 | Outside stiffeners: rear panel upper edge, burner wall upper and lower edge |
| 1333 | 2 | Chamber: top to front hem, rear roof edge (inside) |
| 94 | 1 | Motor compartment: top to front hem |

Welded frames, 3 pieces with the same cuts:

- Motor compartment: left frame and mirrored partition frame, plain steel angle 30 x 30 x 3 from stock, approx. 4.2 m
- Chamber right side: same hand as the partition frame, stainless angle 20 x 20 x 3, approx. 2.1 m


| Part | Qty | Outside length (mm) | Mitre cuts (degrees from square) |
|---|---|---|---|
| Bottom | 3 | 570 | 45 / 45 |
| Rear | 3 | 300 | 45 / 19.8 |
| Slope | 3 | 298.3 | 19.8 / 25.2 |
| Top | 3 | 380 | 25.2 / 45 |
| Front | 3 | 530 | 45 / 45 |

The stainless frame needs 2.08 m plus kerfs, so one 2 m bar is not quite enough. Tack all frames flat on the same template, check the diagonals, then weld. Grind the welds flush on the outer faces, the panels lie on them. Prime and paint the steel frames all round before cladding (heat-resistant paint, no galvanising): bare steel rusts and corrodes the aluminium where they touch when wet. Weld steel with steel filler and keep separate grinding discs and brushes for the stainless frame.

Rivets: approx. 240 pieces of 4 mm, of which approx. 195 stainless (frames, burner wall, rear edges). Hole diameter 4.1 mm.

## CAD and drawings

- `Guide_EN.pdf`, `Guide_DE.pdf`: illustrated build guides with 26 dimension drawings (A3 appendix); cutting plan and shopping list are taken from this file, regenerate them after changes
- `cad/spanferkelgrill_v2.f3d`: current detailed model (assemblies, parametric; the chain is not parametric)
- `cad/spanferkelgrill_v2.step`: the same model for other CAD programs, without parameters
- Rivets and the M5 rail screws are not modelled, only their holes.
- `cad/views/`: screenshots of the current model
- Assumed shapes and sizes until the parts are measured: burners, switches, UFL004 bearings (71 mm bolt spacing), piglet. Gas manifold is only a placeholder.
- `cad/print/`: 3D print files (TPU foot)
- `drawings/drill_plan.pdf`: dimensioned hole positions for all panels
- `drawings/*.dxf`: flat parts, 1:1 in mm, layers CUT and DRILL
- Drawings are snapshots. Regenerate them after every model change.
- Drill the panels first, then transfer the holes to the angles during assembly (match drilling).
- Not modelled yet: cables, final gas supply, gearbox mounting holes. Motor bracket and switch openings are preliminary.

## Spit and drive (proposal, modelled in Fusion)

- Spit tube 30 x 30 x 2 mm. Calculated with 40 kg evenly distributed, simply supported over 1355 mm: approx. 2.2 mm deflection, approx. 35 MPa bending stress.
- Left: drive shaft D20 in one flange bearing UFL004 (on the bearing carrier in the left frame, locks the shaft lengthwise) and one cast iron bearing in the partition, socket (tube 35 x 35 x 2) welded to its end; the spit plugs in.
- Right: removable pin D20 through a grey cast iron flange bearing in the side panel into a turned plug in the spit tube, secured with a cross bolt. The pin slides in the bearing, which takes up the thermal expansion of the spit.
- Spit bearings: two identical parts (partition and right side panel), milled in one piece from the cast iron bar in stock (approx. 20 x 40 x 250 mm). Rhombic flange 40 x 70 x 8 mm (right side: flange in the chamber; partition: flange in the motor compartment), boss D30 x 10 mm through the panel, bore 20.2 mm. Two M6 x 10 screws from the other side into M6 threads in the flange, 52 mm apart, one above and one below. Right flange not thicker than 8 mm, otherwise the spit cannot be removed. Partition boss not longer than 10 mm, otherwise it touches the drive socket. Rusts, so season or wipe with cooking oil after cleaning. Both are finished (2026-12-29) and within tolerance: bore 20.1 mm, the 20 mm shaft turns easily.
- Lynch pin D4 through the pin, about 5 mm inside the bearing flange: keeps the spit from creeping out of the drive socket.
- Removal: remove lynch pin and cross bolt, pull the pin, slide the spit approx. 45 mm to the right (50 mm available), lift it out.
- Forks: collars from the socket tube, welded prongs D8, clamped with M8 screws.
- Chain 06B-1, 16:46 teeth, centre distance 200 mm (199.6 mm for a tight chain), 74 links; motor bracket with slotted holes for tensioning.
- Chain guard and motor compartment cover required.

## Burner mounting, tensioner and covers (modelled in Fusion)

- Decided 2026-12-30: the wire grilles are removed. The reflector rim lies against the rear side of the burner wall and is fixed with four M4 screws per head through the former grille holes. This replaces the retaining strips and all adjusting screws.
- Burner wall: four openings 272 x 217 mm with 41 mm corner radius, so the wall covers the 9 mm rim and nothing of the reflector opening. 16 holes 4.5 mm; mark them from the real burners instead of drilling to the drawing.
- Use lock nuts on the rear and tighten only lightly, so that the reflector can expand. To take out a head, undo its four screws.
- Planned (2026-12-30): turn the plastic plate with knob and piezo igniter by 180 degrees around the valve spindle, so the igniter points away from the reflector. Not modelled yet. Conditions: the off/low/high marks on the plate are then wrong and must be renewed, the ignition cable must reach without tension and without touching the reflector, no gas joint is opened. The manual forbids modifications; done at the builder's own risk.
- To check on the real units: M4 fits through the grille holes, screw heads stay clear of the ceramic, nuts sit flat behind the rim, no contact of valve, piezo or hose with neighbours. Without the grille nothing protects the ceramic plates: keep meat, foil and tools away and clean only when cold.
- Chain tension: slotted holes in the motor bracket, approx. +/- 6 mm.
- Motor bracket: 3 layers of 2 mm sheet riveted together, 6 mm in total.
- Chain guard: the closed motor compartment. Bottom sheet, control panel and left cover are screwed, not riveted. Ventilation slots are 6 mm wide with round ends, so each can be milled in one pass with a 6 mm end mill. The slots in the left cover run parallel to the sloped edge, 14 mm apart; the first centre line is 100 mm from that edge.
- Never run the motor with a cover removed. Pull the mains plug first.

## Shopping list (draft)

| Item | Qty | Note | When |
|---|---|---|---|
| Stainless square tube 30 x 30 x 2, 1.4301 | 1.3 m | Spit | now |
| Stainless square tube 35 x 35 x 2, 1.4301 | 0.2 m | Socket and fork collars; must slide over the 30 mm tube, deburr the inner weld seam | now |
| Stainless round bar D20 | 0.5 m | Drive shaft, removable pin | now |
| Stainless round bar D30 | 0.1 m | Turned plug for spit tube and socket | now |
| Stainless round bar D8 | 1.2 m | Fork prongs, cross bars, pin handle | now |
| Flange bearing UFL004 (20 mm bore) | 1 | Drive shaft, on the bearing carrier in the left frame | now |
| Stainless pan head screws M6 x 10 | 4 | Two spit bearings (made from cast iron in stock) | now |
| Lynch pin or spring cotter D4, stainless | 1 | Axial stop on the removable pin | now |
| Stainless screws/nuts M6 and M8 | set | Bearings, clamps | now |
| Stainless wire or U-bolts | set | Fixing the pig's back to the spit | now |
| Sprocket 06B-1, 46 teeth | 1 | Bore to 20 mm, keyway or clamping | after measuring the motor |
| Sprocket 06B-1, 16 teeth | 1 | Bore to 14 mm with keyway | after measuring the motor |
| Chain 06B-1 with connecting link | 1 m | 74 links = approx. 0.7 m | after measuring the motor |
| Steel round bar D14 and key | 0.15 m | Motor stub shaft 89 mm, key 5 x 5 | after measuring the motor |
| Aluminium angle 20 x 20 x 2, 2 m | 5 | Housing | with housing |
| Stainless angle 20 x 20 x 3, 1.4301 | 1 x 1.5 m + 1 x 1.0 m | Right welded frame | with housing |
| Plain steel angle 30 x 30 x 3 | 4.2 m net, in stock | Two motor compartment frames; check that the lengths are sufficient | - |
| LED lamp GU10 (Paulmann) | 1 | Chamber light; exact type, length and permitted temperature open | after the trial run |
| Round tiltable recessed ring for GU10 with ceramic GU10 socket, flange approx. D82 mm, 68 mm cutout, with spring clips | 1 | Chamber light; metal, not plastic | after the trial run |
| Glass ceramic pane (stove glass) 100 x 100 x 4 mm, stove sealing tape | 1 | Light window | with housing |
| Stainless pan head screws M4 x 35, 3 nuts each, body washer M4 x 20 and sleeve 6 mm (7 mm outside) each | 4 | Light window and lamp plate | with housing |
| Rocker switch, 22 x 30 mm cutout, rated for 230 V | 1 | Chamber light | with housing |
| Heat-resistant paint | 1 can | Steel frames | with housing |
| Aluminium angle 50 x 30 x 3, 2 m | 2 | Bottom rails | with housing |
| GN container 1/1-40, stainless | 4 | Drip tray, 530 x 325 mm each. Buy before cutting the rails and check the body: max. 507 mm long | with housing |
| Stainless pan head screws M4 x 12 with stainless all-metal lock nuts | 16 | Burners to burner wall, four per head through the former grille holes | with burner wall |
| Screws M6 x 55 with nuts, spacers 12 mm + 20 mm each | 4 | Motor bracket to partition, motor heat shield clamped between the spacers | after measuring the motor |
| Stainless countersunk screws M8 x 16, 90 degrees | 6 | Feet, from above through the rails | with housing |
| Extension nuts M8 x 40, 13 mm across flats, stainless | 6 | Feet | with housing |
| Jam nuts M8 (4 mm), stainless | 6 | Lock the feet | with housing |
| Rubber buffers D25 x 20 mm with stud M8 x 23, or printed TPU feet with hexagon bolt M8 x 35, washer M8 and a second jam nut each | 6 | Feet; soft enough not to scratch the table | with housing |
| Stainless pan head screws M4 x 25 with washers and nuts, spacers 12 mm | 2 | Front fixing of the motor heat shield | with housing |
| Stainless screws M4 | 33 | 14 for the control panel, 8 for the bottom sheet, 11 for the left cover (M4 x 8); tap M4 into the 3 mm frames (3.3 mm core hole), clearance holes 4.5 mm in the sheets | with housing |
| Stainless screws M5 with lock nuts | 6 | Frames to rails | with housing |
| Stainless countersunk screws M4 x 30, 90 degrees, with washers and all-metal lock nuts | 10 | Heat shield, plus 10 steel spacers 22 mm (10 mm outside, 4.5 mm bore) | with burner wall |
| Steel sheet 1 mm, not galvanised | 1345 x 200 mm | Heat shield | with burner wall |
| Stainless blind rivets 4 mm | approx. 210 | Frames (sheet + angle = 5 mm grip), burner wall and rear edges (4 mm grip) | with burner wall |
| Aluminium blind rivets 4 mm | approx. 60 | Cool area; sheet + angle = 4 mm grip | with housing |
| Folding chest handles, stainless, base 100 x 57 mm, 50 kg, set of 4 | 1 | Carrying handles, two per side | with housing |
| Stainless pan head screws M5 x 16 | 8 | Lower handle screws; 4 lock nuts (right), 4 steel weld nuts M5 (left) | with housing |
| Stainless blind rivets 4.8 mm | 8 | Upper handle holes (4.9 mm) | with housing |
| Flat steel 60 x 4, 0.51 m | 1 | Bearing carrier in the left frame | with housing |
| Steel threaded rod M8 (not galvanised), 25 mm, with lock nuts | 2 | Welded bearing studs | with housing |
| Rubber-sheathed mains cable 3 x 1.5 mm2 (H07RN-F) with earthed plug | 1 | Motor is supplied without cable | after measuring the motor |
| Cable gland M20, heat-resistant | 1 | Strain relief in the rear panel | with housing |
| Main switch, 230 V | 1 | Control panel | after measuring the motor |
| Closed terminal box approx. 80 x 80 x 40 mm with terminals | 1 | Motor compartment | after measuring the motor |
| Silicone-insulated wire 1.5 mm2, incl. green/yellow, ferrules, ring terminals, M6 earth stud with toothed washers | 1 set | Internal wiring and earthing | after measuring the motor |
| Portable RCD (30 mA) | 1 | If the outdoor socket has none | before the trial run |
| Gas manifold, hoses, regulator | 1 set | Only after consulting the gas specialist | last |
