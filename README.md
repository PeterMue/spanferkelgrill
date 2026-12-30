# Suckling Pig Roaster (Spanferkelgrill)

![Rendering of the roaster](cad/views/rendering.jpg)

A self-built tabletop roaster for a suckling pig of up to 20 kg. Four gas infrared burners in the sloped rear wall heat from behind and above, and a geared motor turns the spit. The housing is made of flat 2 mm aluminium sheets on three welded frames: no bending and no aluminium welding.

> [!CAUTION]
> **This is an unfinished, untested private design. Building or using it can cause fire, explosion, carbon monoxide poisoning, electric shock, burns and other serious or fatal injuries.**
>
> - **Not built, not tested, not certified.** Nobody has verified the design, the calculations or the drawings. They may contain errors.
> - **The gas burners are not approved for this use.** The manufacturer sells them for space heating only and does not allow modifications. Do not build the burner wall or operate the burners in this housing unless the manufacturer and a qualified gas specialist have cleared it.
> - **Gas and 230 V work belongs in qualified hands.** The gas system must be specified and leak-tested by a gas specialist, and the electrical connection made or checked by an electrician. There is no wiring diagram yet.
> - **Many dimensions are assumptions.** Flange bearing, switches, handles and lamp have not been measured, the motor bracket has not been tried on the real gearbox. Measure the real parts before cutting anything that depends on them.
>
> **No liability:** everything in this repository is provided as is, without any warranty. I take no responsibility for failures of the design, or for any damage, injury or loss that results from building, modifying or using it. If you use any of it, you do so entirely at your own risk and are responsible for checking it yourself and for complying with the rules that apply where you live.

## Key data

| | |
|---|---|
| Size (L x D x H) | 1517 x 570 x 530 mm, plus feet |
| Pig | Max. 20 kg, for approx. 20 guests |
| Heat | 4 infrared burners Güde GHS 4200, LPG 50 mbar, max. 18 kW and approx. 1.3 kg gas per hour in total |
| Drive | Worm gear motor 120 W with speed control, chain stage 16:46, spit at 4-5.9 rpm |
| Spit | Stainless square tube 30 x 30 x 2 mm, removable |
| Fat trays | 4 stainless GN 1/1-40 containers |
| Placement | On a table, outdoors only |

## Documents

| File | Content |
|---|---|
| [Guide_EN.pdf](Guide_EN.pdf) | English build guide with 26 dimension drawings (A3 appendix) |
| [Guide_DE.pdf](Guide_DE.pdf) | The same guide in German |
| [REQUIREMENTS.md](REQUIREMENTS.md) | Requirements, design decisions, cutting plan and shopping list |
| [docs/components.md](docs/components.md) | Data and links for burners and motor |
| [drawings/drill_plan.pdf](drawings/drill_plan.pdf) | Hole positions of the flat parts |
| [drawings/](drawings/) | Flat parts as DXF, 1:1 in mm |
| [cad/spanferkelgrill_v2.f3d](cad/spanferkelgrill_v2.f3d) | Current Fusion model, parametric |
| [cad/spanferkelgrill_v2.step](cad/spanferkelgrill_v2.step) | The same model as STEP for other CAD programs |
| [cad/print/tpu_foot.stl](cad/print/tpu_foot.stl) | Foot for 3D printing in TPU |
| [cad/views/](cad/views/) | Pictures of the model |
| [cam/](cam/) | LinuxCNC programs and setup sheet (German) for the cast iron spit bearings. Both parts were milled with them on the author's machine on 2026-12-29 and are within tolerance. On another machine check tools, zero point and clamping yourself |
| [tools/](tools/) | Scripts that generate drawings, pictures and guides |

## Views

| Front right | Rear right, burner side |
|---|---|
| ![Front right](cad/views/steps/view_fr.jpg) | ![Rear right](cad/views/steps/view_rr.jpg) |
| **Rear left** | **Left, motor end** |
| ![Rear left](cad/views/steps/view_rl.jpg) | ![Left](cad/views/steps/view_left.jpg) |

The piglet is only a simplified shape.

## How it works

- **Housing:** three welded frames carry the aluminium panels, which are riveted on. The two outer frames and the partition frame stand on two aluminium angle rails with six adjustable feet.
- **Heat:** the wire grilles of the burners are removed. The reflector rims lie against the rear of the burner wall and are screwed on through the former grille holes, with the backs of the burners open to the air. Hot gas leaves through a gap along the upper edge of the burner wall. A steel heat shield protects the roof.
- **Drive:** motor, chain, controller and electrics are in a separate compartment on the left. An aluminium heat shield with an air gap covers the motor side of the partition.
- **Spit:** it plugs into a socket on the drive shaft. On the right, a removable pin holds it in a cast iron bearing that also takes up the thermal expansion.
- **Fat:** four GN containers hang between the rails and can be lifted out.
- **Light:** a GU10 spot in the motor compartment shines through a glass ceramic window.
- **Service:** the left side panel is a screwed cover that gives access to the drive and the electrics.
- **Roof:** the top is flush and may keep sauce warm (max. approx. 5 kg). The estimated 60-130 °C still has to be measured.

## Building it

This is the short version. The [build guide](Guide_EN.pdf) contains all details and the dimension drawings.

### What can start when

| Part | Start | Waiting for |
|---|---|---|
| Spit, forks, cast iron bearings | now | material |
| Partition and right frame | now | material |
| Left frame with bearing carrier | after measuring | UFL004 bearing, handles |
| Rails | after measuring | GN containers |
| Motor bracket, sprockets, control panel | after measuring | motor and controller |
| Burner wall | last | clearance and real burners |

The [cutting plan](REQUIREMENTS.md#cutting-plan-2-sheets-of-2000-x-1000-mm-flat-parts-3-mm-kerf) needs two aluminium sheets of 2000 x 1000 mm. The [shopping list](REQUIREMENTS.md#shopping-list-draft) shows when to buy which part.

### General rules

- No galvanised parts in the hot area or in contact with food.
- Rivet holes 4.1 mm. For M4 screws: 3.3 mm core holes in the frames, 4.5 mm clearance holes in the sheets.
- Stainless rivets in the hot area; aluminium rivets are fine in the cool area.
- Drill the panels first, then transfer the holes to frames and angles during assembly.

### 1. Weld the three frames

![Frames](cad/views/steps/s1.jpg)

Two frames are plain steel angle, the right one is stainless. All three have the same outside dimensions; the partition frame is the mirror image of the left one. The left frame also gets the carrier for the drive shaft bearing. Grind the outer faces flat, then prime and paint the steel frames.

### 2. Rails, feet and base

![Rails and base](cad/views/steps/s2.jpg)

Screw the frames onto the two rails and check the clear width of 509.5 mm for the GN containers. The feet hang on countersunk screws from above, with extension nuts and rubber or printed TPU feet that adjust by approx. +5 / -4 mm.

### 3. Panels

![Panels](cad/views/steps/s3.jpg)

Rivet the partition, right side, rear panel and burner wall to frames and angles. Keep the vent gap at the upper edge of the burner wall open. Compare the burner wall with your real burners before cutting it.

### 4. Bearings, motor and chain

![Drive](cad/views/steps/s4.jpg)

The order matters: partition bearing, motor heat shield, bearing in the left frame, then the shaft from the chamber side. The motor bracket has slotted holes to tension the chain.

### 5. Light and electrics

![Electrics](cad/views/steps/s5.jpg)

Clamp the glass pane lightly between sealing tape, with the lamp plate behind it. All metal parts are connected to protective earth. There is no wiring diagram yet. A qualified electrician must make or check the connection.

### 6. Burners and gas

![Burners](cad/views/steps/s6.jpg)

Remove the wire grille, hold each burner against the rear of the burner wall and fix it with four M4 screws through the former grille holes. Tighten only lightly so that the reflector can expand. Manifold, hoses, regulator and leak test are a job for a gas specialist.

### 7. Roof and heat shield

![Roof](cad/views/steps/s7.jpg)

The steel heat shield hangs 22 mm below the roof on spacers. Its oversized holes leave room for expansion. Only the heat shield screws are countersunk; the rivets are not.

### 8. Spit

![Spit](cad/views/steps/s8.jpg)

Plug the spit into the socket, push the pin through the right bearing, and secure it with cross bolt and lynch pin. To remove it, pull the pin, slide the spit 45 mm to the right and lift it out.

### 9. Cover, handles and finish

![Finished housing](cad/views/steps/s9.jpg)

Fit the four folding handles, connect the earth lead to the left cover, then screw on the cover and the control panel. Hang in the GN containers.

## Safety

- Outdoors only, on a level, non-combustible surface, and never unattended.
- Keep combustible materials at least 2 m away in the radiation direction and 1.5 m on all other sides.
- Run it only through a 30 mA RCD.
- The left cover is also the chain guard. Pull the mains plug before removing it, and never run the motor without it.
- Keep the vent gap and the ventilation slots clear.
- Carry the roaster only when cold and empty, without pig, containers and gas bottle.
- Before the first use, do a trial run of about one hour without a pig. Measure the temperatures of roof, burner wall, rails and motor compartment. The guides contain a checklist.

## Changing the design

The Fusion model is the source for drawings and pictures. After a change, regenerate them with the scripts described in [tools/README.md](tools/README.md), then check the texts in the guides and in this file.

## License

Copyright (c) 2026 PeterMue

- **Design, drawings, pictures and documents:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt them, also commercially, if you give credit and state your changes.
- **Scripts in `tools/`:** [MIT License](tools/LICENSE).

Both licenses exclude warranty and limit liability. The safety warning at the top of this page applies as well.
