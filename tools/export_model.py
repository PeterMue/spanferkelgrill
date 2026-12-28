import adsk.core, adsk.fusion, math
app = adsk.core.Application.get()
V = adsk.core.ValueInput.createByString; P = adsk.core.Point3D.create
O = adsk.fusion.DimensionOrientations; F = adsk.fusion.FeatureOperations
SPD = adsk.fusion.PatternDistanceType.SpacingPatternDistanceType
SC = "((depth_base - depth_top) / slope_l)"; SS = "((height_front - height_rear) / slope_l)"
def Sn(s, n): return (f"depth_base - ({s}) * {SC} + ({n}) * {SS}", f"height_rear + ({s}) * {SS} + ({n}) * {SC}")
def coll(xs):
    o = adsk.core.ObjectCollection.create()
    for x in xs: o.add(x)
    return o
class Ctx:
    def __init__(c, d, name=None, comp=None):
        c.d = d
        if comp is None:
            c.occ = d.rootComponent.occurrences.addNewComponent(adsk.core.Matrix3D.create()); comp = c.occ.component; comp.name = name
        c.c = comp; c.ex = comp.features.extrudeFeatures; c.pf = comp.features.rectangularPatternFeatures
        c.FR = {"XY": (comp.xYConstructionPlane, lambda u,v:(u,v,0), (0,0,1)), "YZ": (comp.yZConstructionPlane, lambda u,v:(0,u,v), (1,0,0)), "XZ": (comp.xZConstructionPlane, lambda u,v:(u,0,v), (0,1,0))}
        c.AX = {"x": comp.xConstructionAxis, "y": comp.yConstructionAxis, "z": comp.zConstructionAxis}; c.l2 = None
    def ev(c, e): return c.d.unitsManager.evaluateExpression(e, "cm")
    def profile(c):
        sk = c.c.sketches.add(c.c.yZConstructionPlane); sk.name = "Side profile"; ev = c.ev
        q = [sk.modelToSketchSpace(P(0,a,b)) for a,b in ((ev("depth_base"),0),(ev("depth_base"),ev("height_rear")),(ev("depth_top"),ev("height_front")),(0,ev("height_front")))]
        L = sk.sketchCurves.sketchLines
        l = [L.addByTwoPoints(sk.originPoint, q[0])]
        for t in q[1:]: l.append(L.addByTwoPoints(l[-1].endSketchPoint, t))
        l.append(L.addByTwoPoints(l[-1].endSketchPoint, sk.originPoint))
        for i in (0,1,3,4):
            a, b = l[i].startSketchPoint.geometry, l[i].endSketchPoint.geometry
            (sk.geometricConstraints.addHorizontal if abs(a.y-b.y) < 1e-6 else sk.geometricConstraints.addVertical)(l[i])
        for i, e in ((0,"depth_base"),(1,"height_rear"),(3,"depth_top"),(4,"height_front")):
            sk.sketchDimensions.addDistanceDimension(l[i].startSketchPoint, l[i].endSketchPoint, O.AlignedDimensionOrientation, P(1,1,0)).parameter.expression = e
        c.l2 = l[2]; c.AX["s"] = c.l2; c.prof = sk
        A, B = c.l2.startSketchPoint.worldGeometry, c.l2.endSketchPoint.worldGeometry; n = A.distanceTo(B)
        sv = ((B.y-A.y)/n, (B.z-A.z)/n); nv = (sv[1], -sv[0]); cp = c.c.constructionPlanes
        i = cp.createInput(); i.setByAngle(c.l2, V("90 deg"), c.c.yZConstructionPlane); p = cp.add(i); p.name = "Burner plane"; p.isLightBulbOn = False
        i = cp.createInput(); i.setByDistanceOnPath(c.l2, adsk.core.ValueInput.createByReal(0)); t = cp.add(i); t.name = "Slope normal plane"; t.isLightBulbOn = False
        c.FR["S"] = (p, lambda u,v:(u, A.y+sv[0]*v, A.z+sv[1]*v), (0,nv[0],nv[1]))
        c.FR["T"] = (t, lambda u,v:(u, A.y+nv[0]*v, A.z+nv[1]*v), (0,sv[0],sv[1]))
        sk.isVisible = False; return sk
    def sk(c, fr, name): return Sk(c, fr, name)
    def bodies(c): return {b.name: b for b in c.c.bRepBodies}
    def box(c, fr, name, u, v, n, du, dv, dn, cut=None, taper=None):
        s = Sk(c, fr, name); ev = c.ev; u2, v2 = f"{u} + {du}", f"{v} + {dv}"
        r = s.sk.sketchCurves.sketchLines.addTwoPointRectangle(s.pt(ev(u),ev(v)), s.pt(ev(u2),ev(v2)))
        if not any(isinstance(g, (adsk.fusion.HorizontalConstraint, adsk.fusion.VerticalConstraint)) for g in s.sk.geometricConstraints):
            for i in range(4):
                l = r.item(i); a, b = l.startSketchPoint.geometry, l.endSketchPoint.geometry
                (s.sk.geometricConstraints.addHorizontal if abs(a.y-b.y) < 1e-6 else s.sk.geometricConstraints.addVertical)(l)
        s.loc(r.item(0).startSketchPoint, u, v); s.loc(r.item(1).endSketchPoint, u2, v2)
        return s.ext(name, n, dn, cut, taper)
    def cyl(c, fr, name, u, v, dia, n, dn, cut=None, taper=None):
        s = Sk(c, fr, name); q = s.sk.sketchCurves.sketchCircles.addByCenterRadius(s.pt(c.ev(u),c.ev(v)), c.ev(dia)/2)
        s.loc(q.centerSketchPoint, u, v); s.sk.sketchDimensions.addDiameterDimension(q, P(1,1,0)).parameter.expression = dia
        return s.ext(name, n, dn, cut, taper)
    def join(c, name, tools):
        B = c.bodies(); i = c.c.features.combineFeatures.createInput(B[tools[0]], coll([B[t] for t in tools[1:]])); i.operation = F.JoinFeatureOperation
        f = c.c.features.combineFeatures.add(i); f.name = "Join " + name
        c.bodies()[tools[0]].name = name if tools[0] in c.bodies() else name
    def pat(c, ents, axis, q, sp, name=None, other=None):
        i = c.pf.createInput(coll(ents), c.AX[axis], V(q), V(sp), SPD)
        i.setDirectionTwo(c.AX[other or ("x" if axis != "x" else "y")], V("1"), V("10 mm")); p = c.pf.add(i)
        if name: p.name = name
        return p
    def fillet(c, body, dirv, r, pick=None):
        es = []
        for e in c.bodies()[body].edges:
            g = e.geometry
            if isinstance(g, adsk.core.Line3D):
                a, b = g.startPoint, g.endPoint; w = (b.x-a.x, b.y-a.y, b.z-a.z); n = math.sqrt(sum(t*t for t in w))
                if abs(abs(sum(p*q for p,q in zip(w,dirv))/n)-1) < 1e-3 and (pick is None or pick(a,b)): es.append(e)
        i = c.c.features.filletFeatures.createInput(); i.addConstantRadiusEdgeSet(coll(es), V(r), False); return c.c.features.filletFeatures.add(i)
class Sk:
    def __init__(s, c, fr, name):
        pl, s.m, n = c.FR[fr]; s.c = c; s.sk = c.c.sketches.add(pl); s.sk.name = name
        g = pl.geometry.normal; s.sg = "" if g.x*n[0]+g.y*n[1]+g.z*n[2] > 0 else "-"; s.o = s.sk.originPoint
        if fr in "ST":
            z = s.pt(0,0); r = s.sk.project(c.l2 if fr == "S" else c.l2.startSketchPoint).item(0)
            if fr == "S": r.isConstruction = True; s.o = min((r.startSketchPoint, r.endSketchPoint), key=lambda p: p.geometry.distanceTo(z))
            else: s.o = r
        a, b = s.pt(0,0), s.pt(1,0); s.uh = abs(b.x-a.x) > .5
    def pt(s, u, v): return s.sk.modelToSketchSpace(P(*s.m(u,v)))
    def loc(s, p, ue, ve):
        for e, hor in ((ue, s.uh), (ve, not s.uh)):
            val = s.c.ev(e)
            if abs(val) < 1e-6: (s.sk.geometricConstraints.addVerticalPoints if hor else s.sk.geometricConstraints.addHorizontalPoints)(s.o, p)
            else: s.sk.sketchDimensions.addDistanceDimension(s.o, p, O.HorizontalDimensionOrientation if hor else O.VerticalDimensionOrientation, P(1,1,0)).parameter.expression = e if val > 0 else f"-({e})"
    def ext(s, name, n0, dn, cut=None, taper=None):
        i = s.c.ex.createInput(coll(s.sk.profiles), F.CutFeatureOperation if cut else F.NewBodyFeatureOperation)
        i.startExtent = adsk.fusion.OffsetStartDefinition.create(V(f"{s.sg}({n0})"))
        if taper:
            i.setOneSideExtent(adsk.fusion.DistanceExtentDefinition.create(V(dn)), adsk.fusion.ExtentDirections.NegativeExtentDirection if s.sg else adsk.fusion.ExtentDirections.PositiveExtentDirection, V(taper))
        else: i.setDistanceExtent(False, V(f"{s.sg}({dn})"))
        if cut: i.participantBodies = [s.c.bodies()[b] for b in cut]
        f = s.c.ex.add(i); f.name = name; s.sk.isVisible = False
        if not cut: f.bodies.item(0).name = name
        return f
def design():
    d = adsk.fusion.Design.cast(app.activeDocument.products.itemByProductType("DesignProductType")); assert d.userParameters.itemByName("model_version"), "wrong active document: " + app.activeDocument.name
    return d
def health(d):
    adsk.doEvents(); print("timeline", d.timeline.count, "unhealthy", [d.timeline.item(i).name for i in range(d.timeline.count) if d.timeline.item(i).healthState != 0])
def run(_context: str):
    import json
    d = design(); C = {c.name: c for c in d.allComponents}; h = Ctx(d, None, C["Housing"])
    health(d)
    ev = h.ev; A3 = P(0,ev("depth_base"),ev("height_rear")); L = ev("slope_l"); sv = ((ev("depth_top")-A3.y)/L,(ev("height_front")-A3.z)/L)
    M = {"Side left":0,"Partition":0,"Side right":0,"Top":1,"Rear panel":2,"Front hem":2,"Control panel":2,"Burner wall":3,"Bottom sheet":1,"Motor bracket (preliminary)":0,"Rail front":1,"Rail rear":1,"Side sheet right":1,"Motor heat shield":0,"Spit bearing (cast iron)":0,"Lamp plate":0,"Bearing carrier":0}
    fn = {0: lambda p:(p.y,p.z), 1: lambda p:(p.x,p.y), 2: lambda p:(p.x,p.z), 3: lambda p:(p.x,(p.y-A3.y)*sv[0]+(p.z-A3.z)*sv[1])}
    out = {}
    for b in [b for n in ("Housing","Compartment cover","Drive","Side sheets","Motor heat shield","Chamber light (GU10, assumed)") for b in C[n].bRepBodies]:
        if b.name not in M: continue
        g = fn[M[b.name]]; fc = max((f for f in b.faces if isinstance(f.geometry, adsk.core.Plane) and (not b.name.startswith('Rail') or abs(f.geometry.normal.z) > .9)), key=lambda f: f.area); L_, C_ = [], []; SL = []; skip = set()
        if b.name in ("Side left","Bottom sheet"):   # slots with round ends: centre 1, centre 2, width
            for lp in fc.loops:
                a = [e.geometry for e in lp.edges if isinstance(e.geometry, adsk.core.Arc3D)]
                if lp.isOuter or lp.edges.count != 4 or len(a) != 2: continue
                SL.append([round(t*10,2) for q in sorted((g(k.center) for k in a), key=lambda t: (t[1], t[0])) for t in q]+[round(a[0].radius*20,2)]); skip |= {e.tempId for e in lp.edges}
        for e in fc.edges:
            if e.tempId in skip: continue
            c = e.geometry
            if isinstance(c, adsk.core.Circle3D): C_.append([*(round(t*10,2) for t in g(c.center)), round(c.radius*20,2)])
            elif isinstance(c, adsk.core.Arc3D):
                ok, t0, t1 = c.evaluator.getParameterExtents(); ok, ps = c.evaluator.getPointsAtParameters([t0+(t1-t0)*k/12 for k in range(13)]); ps = [g(q) for q in ps]
                L_ += [[round(t*10,2) for t in (*ps[k],*ps[k+1])] for k in range(12)]
            else: L_.append([*(round(t*10,2) for t in g(e.startVertex.geometry)), *(round(t*10,2) for t in g(e.endVertex.geometry))])
        out[b.name] = {"lines": L_, "holes": sorted(C_), "slots": sorted(SL)}
    json.dump(out, open("@ROOT@/tools/work/parts.json","w"))
    em = d.exportManager; print("f3d", em.execute(em.createFusionArchiveExportOptions("@ROOT@/tools/work/full.f3d")))
    print({k:(len(v["lines"]),len(v["holes"])) for k,v in out.items()})
    A = []
    for b in list(C["Housing"].bRepBodies)+list(C["Burner cradle (preliminary)"].bRepBodies):
        if b.name.startswith(("Angle","Stiffener","Hold-down")): A.append((b.name, round(max(e.length for e in b.edges if isinstance(e.geometry, adsk.core.Line3D))*10,1)))
    json.dump(A, open("@ROOT@/tools/work/angles.json","w")); print("ANGLES", A)
