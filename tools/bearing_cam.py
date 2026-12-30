# Milling of one spit bearing (Fusion Manufacture), run twice. Rebuilds manufacturing model, setup, toolpaths and cam/*.ngc.
# Blank 75 x 44.5 mm, underside faced, two M6 threads at X -26 and 26, screwed to a sacrificial plate from below.
import adsk.cam
SX, SY, SZ = 75, 44.5, 21   # blank; SZ = highest expected thickness after facing the underside
def layout(c):
    for n in list(c.ncPrograms): n.deleteMe()
    for q in list(c.setups): q.deleteMe()
    for m in list(c.manufacturingModels): m.deleteMe()
    mi = c.manufacturingModels.createInput(); mi.name = "Spit bearing"; o = c.manufacturingModels.add(mi).occurrence; K = o.component
    dr = next(a for a in o.childOccurrences.item(0).childOccurrences if a.component.name == "Drive")
    A = K.features.copyPasteBodies.add(next(b for b in dr.bRepBodies if b.name == "Spit bearing (cast iron)")).bodies.item(0); A.name = "Bearing"
    base = min((q for q in A.faces if isinstance(q.geometry, adsk.core.Plane) and abs(q.geometry.normal.x) > .9), key=lambda q: q.geometry.origin.x); x0 = base.geometry.origin.x
    pi = K.constructionPlanes.createInput(); pi.setByOffset(base, V("0 mm")); pl = K.constructionPlanes.add(pi); pl.name = "Plate surface"
    def sk(name, pts, close=True):
        s = K.sketches.add(pl); s.name = name; t = [s.modelToSketchSpace(P(x0, 23-y/10, 27+x/10)) for x, y in pts]; Li = s.sketchCurves.sketchLines; l = [Li.addByTwoPoints(t[0], t[1])]
        for q in t[2:]: l.append(Li.addByTwoPoints(l[-1].endSketchPoint, q))
        if close: l.append(Li.addByTwoPoints(l[-1].endSketchPoint, l[0].startSketchPoint))
        for q in l: q.isFixed = True
        return s
    box = lambda a, b: [(-a,-b),(a,-b),(a,b),(-a,b)]
    st = sk("Blank", box(SX/2, SY/2)); sk("Clearing area", box(50, 35)); z = sk("Zero point", [(0,0),(26,0)], False)
    i = K.features.extrudeFeatures.createInput(st.profiles.item(0), F.NewBodyFeatureOperation); i.setDistanceExtent(False, V(f"{SZ if pl.geometry.normal.x > 0 else -SZ} mm")); R = K.features.extrudeFeatures.add(i).bodies.item(0); R.name = "Blank"
    A = next(b for b in K.bRepBodies if b.name == "Bearing"); i = c.setups.createInput(adsk.cam.OperationTypes.MillingOperation); i.name = "Spit bearing (run twice)"; i.models = [A]; i.stockMode = adsk.cam.SetupStockModes.SolidStock; i.stockSolids = [R]
    s = c.setups.add(i); p = s.parameters; ln = z.sketchCurves.sketchLines.item(0); top = max((f for f in A.faces if isinstance(f.geometry, adsk.core.Plane) and abs(f.geometry.normal.x) > .9), key=lambda f: f.geometry.origin.x)
    p.itemByName("wcs_orientation_mode").expression = "'axesZX'"; p.itemByName("wcs_orientation_axisZ").value.value = [top]; p.itemByName("wcs_orientation_axisX").value.value = [ln]
    p.itemByName("wcs_origin_mode").expression = "'point'"; p.itemByName("wcs_origin_point").value.value = [ln.startSketchPoint]
    print("setup", s.error, [round(v, 2) for q in s.workCoordinateSystem.getAsCoordinateSystem() for v in q.asArray()]); o.childOccurrences.item(0).isLightBulbOn = False
    return s, K
def run(_context: str):
    app.userInterface.workspaces.itemById("CAMEnvironment").activate(); adsk.doEvents()
    c = adsk.cam.CAM.cast(app.activeDocument.products.itemByProductType("CAMProductType")); s, K = layout(c)
    B = {b.name: b for b in K.bRepBodies}; S = {q.name: q for q in K.sketches}; TL = adsk.cam.CAMManager.get().libraryManager.toolLibraries; tools = {}
    parts = [B["Bearing"]]; X0 = 150.7
    def tool(lib, idx, nr, dia):
        t = TL.toolLibraryAtURL(adsk.core.URL.create("cloud://"+lib)).item(idx); assert abs(t.parameters.itemByName("tool_diameter").value.value*10-dia) < 1e-6
        t.parameters.itemByName("tool_number").expression = str(nr); return t
    T = {27: tool("Garant",0,27,8), 10: tool("mill",14,10,4)}
    cut = {27:(3200,800,300), 10:(3200,300,100)}
    near = lambda a, b: abs(a-b) < 1e-4
    cyl = lambda b, d: [f for f in b.faces if isinstance(f.geometry, adsk.core.Cylinder) and near(f.geometry.radius*20, d)]
    def circ(b, d, z): return next(e for e in b.edges if isinstance(e.geometry, adsk.core.Circle3D) and near(e.geometry.radius*20, d) and near(e.geometry.center.x, X0+z/10))
    def outline(b):
        f = next(f for f in b.faces if isinstance(f.geometry, adsk.core.Plane) and abs(f.geometry.normal.x) > .9 and near(f.geometry.origin.x, X0)); return list(next(l for l in f.loops if l.isOuter).edges)
    def op(strategy, name, nr, geo=None, notes="", **k):
        i = s.operations.createInput(strategy); i.tool = T[nr]; i.displayName = name; p = i.parameters
        n, f, pl = cut[nr]; k = {"tool_spindleSpeed": f"{n} rpm", "tool_feedCutting": f"{f} mm/min", "tool_feedPlunge": f"{pl} mm/min", "tool_coolant": "'disabled'", **k}
        if strategy not in ("drill",): k.setdefault("tool_feedRamp", f"{pl} mm/min"); 
        def put(p):
            for a, v in k.items():
                q = p.itemByName(a)
                if q is None: print("  no parameter", strategy, a); continue
                try: q.expression = v
                except RuntimeError as e: print("  rejected", strategy, a, v, str(e)[:80])
        put(p); o = s.operations.add(i); p = o.parameters
        for a, (kind, g) in (geo or {}).items():
            v = p.itemByName(a).value
            if kind == "faces": v.value = g; continue
            cs = v.getCurveSelections(); cs.clear()
            for x in g:
                if kind == "sketch": q = cs.createNewSketchSelection(); q.inputGeometry = [x]
                else: q = cs.createNewChainSelection(); q.inputGeometry = x; q.isReverted = kind == "chain reversed"
            v.applyCurveSelections(cs)
        if notes: o.notes = notes
        return o
    area = {"machiningBoundarySel": ("sketch", [S["Clearing area"]])}; box = dict(boundaryMode="'selection'", boundaryContainment="'inside'"); sb = "'from stock bottom'"
    H = lambda top, bot: dict(topHeight_mode=sb, topHeight_offset=f"{top} mm", bottomHeight_mode=sb, bottomHeight_offset=f"{bot} mm")
    op("adaptive", "1 Rough outside", 27, area, **box, optimalLoad="0.8 mm", maximumStepdown="11 mm", fineStepdown="11 mm", stockToLeave="0.3 mm", verticalStockToLeave="0.3 mm", machineCavities="false", bottomHeight_mode=sb, bottomHeight_offset="-0.2 mm")
    op("horizontal", "2 Finish boss top and flange", 27, area, **box, bottomHeight_mode=sb, bottomHeight_offset="8 mm", useStockToLeave="true", stockToLeave="0.3 mm", verticalStockToLeave="0 mm")
    op("adaptive2d", "3 Rough bore", 27, {"pockets": ("chain", [[circ(b,20.2,0)] for b in parts])}, **H(18.5, -0.5), optimalLoad="0.8 mm", doMultipleDepths="true", maximumStepdown="6 mm", fineStepdown="6 mm", stockToLeave="0.3 mm", verticalStockToLeave="0 mm", helicalRampDiameter="7 mm")
    op("contour2d", "4 Finish boss D30", 27, {"contours": ("chain reversed", [[circ(b,30,18)] for b in parts])}, **H(18.5, 8), tool_feedCutting="450 mm/min")
    op("bore", "5 Finish bore D20.2", 27, {"circularFaces": ("faces", [f for b in parts for f in cyl(b,20.2)])}, **H(18.5, -0.5), tool_feedCutting="450 mm/min")
    op("contour2d", "6 Finish flange outline", 27, {"contours": ("chain", [outline(b) for b in parts])}, **H(8.3, -0.2), tool_feedCutting="450 mm/min")
    op("chamfer2d", "7 Chamfer bore 0.5", 10, {"contours": ("chain reversed", [[circ(b,20.2,18)] for b in parts])}, chamferWidth="0.5 mm", chamferTipOffset="0.4 mm", chamferClearance="0.2 mm")
    post(c, s)
def post(c, s):   # one tool per NC program (Personal Use licence); roughing and finishing use the same end mill, kept apart for measuring
    import os, time
    f = c.generateToolpath(s); t = time.time()
    while not f.isGenerationCompleted and time.time()-t < 60: adsk.doEvents(); time.sleep(.1)
    print("generated", f.isGenerationCompleted); out = "@ROOT@/cam"; os.makedirs(out, exist_ok=True)
    for o in s.allOperations: print(o.name, "ok" if o.isToolpathValid and not o.error else "FAILED "+o.error[:200], "|", o.warning[:110].replace("\n"," "), "|", round(c.getMachiningTime(o, 1.0, 204, 5).machiningTime), "s")
    for n in list(c.ncPrograms): n.deleteMe()
    P = adsk.cam.CAMManager.get().libraryManager.postLibrary.postConfigurationAtURL(adsk.core.URL.create("system://linuxcnc.cps"))
    for nr, nm, ops in (("1","rough 8 mm","1 2 3"),("2","finish 8 mm","4 5 6"),("3","chamfer","7")):
        i = c.ncPrograms.createInput(); i.displayName = f"{nr} {nm}"; i.operations = [o for o in s.allOperations if o.name[:1] in ops.split()]; p = i.parameters
        p.itemByName("nc_program_name").expression = f"'100{nr}'"; p.itemByName("nc_program_comment").expression = f"'Spit bearing {nm}'"; p.itemByName("nc_program_output_folder").expression = f"'{out}'"
        n = c.ncPrograms.add(i); n.postConfiguration = P; print(n.name, len(i.operations), "posted", n.postProcess(adsk.cam.NCProgramPostProcessOptions.create()), n.error[:150])
