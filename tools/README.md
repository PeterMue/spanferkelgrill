# Tools

Scripts that generate the drawings, pictures and guides from the Fusion model.

Needs Fusion running with "Gas Spanferkelgrill" open and its MCP server enabled (port 27182), Google Chrome, and Blender for the cover rendering.

    ./tools/run.sh check export drawings images guides

| Step | Result |
|---|---|
| `check` | Clash check and length test. Expected: 0 clash groups (housing), 9 intentional groups (all), 1557 / 1517 mm |
| `export` | `cad/spanferkelgrill_v2.f3d`, `cad/spanferkelgrill_v2.step` and the hole and outline data for the drawings |
| `drawings` | `drawings/*.dxf` and `drawings/drill_plan.pdf`; needs `export` |
| `views` | `cad/views/*.png` |
| `images` | Pictures for the guides, and `cad/views/steps/*.jpg` for the main README |
| `render` | `cad/views/rendering.jpg` with Blender, uses a lot of memory |
| `guides` | `Guide_EN.pdf` and `Guide_DE.pdf`; needs `export` and `images` |

`export` removes the CAM data from the `.f3d`, because it contains local paths, and `check_private.py` stops the script if any are left. The scripts never save the Fusion document. Texts and some dimensions in `draw_de.py`, `draw_en.py`, `guide_en.py` and `guide_de.py` are typed in by hand: check them after model changes. `draw_en.py` takes its geometry from `draw_de.py`. It stops if a text has no English translation, and `guide_de.py` stops if a shopping list row has no German one.

`chain.py` redraws the chain after changes to the sprockets or the motor position.

`bearing_cam.py` builds the Fusion Manufacture setup for the cast iron spit bearings and writes `cam/*.ngc` (LinuxCNC, one program per tool). It uses tools from the author's Fusion cloud library. `bearing_cam_check.py` simulates these programs and compares the result with the part; it needs NumPy.

`pdf_preview.swift` turns PDF pages into images: `swiftc -o pdfx pdf_preview.swift`, then `pdfx file.pdf folder`.

`work/` holds generated files and is not in Git.
