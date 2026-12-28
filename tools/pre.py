def attach(d, comp):
    h = Ctx(d, None, comp); sk = next(s for s in comp.sketches if s.name == "Side profile"); h.prof = sk; h.l2 = sk.sketchCurves.sketchLines.item(2); h.AX["s"] = h.l2
    A, B = h.l2.startSketchPoint.worldGeometry, h.l2.endSketchPoint.worldGeometry; n = A.distanceTo(B); sv = ((B.y-A.y)/n,(B.z-A.z)/n); nv = (sv[1],-sv[0]); pl = {p.name: p for p in comp.constructionPlanes}
    h.FR["S"] = (pl["Burner plane"], lambda u,v:(u,A.y+sv[0]*v,A.z+sv[1]*v), (0,nv[0],nv[1])); h.FR["T"] = (pl["Slope normal plane"], lambda u,v:(u,A.y+nv[0]*v,A.z+nv[1]*v), (0,sv[0],sv[1])); return h
def comp(d, name): return next(c for c in d.allComponents if c.name == name)
def L_(h, name, fr, a, b): h.box(fr, name+" a", *a); h.box(fr, name+" b", *b); h.join(name, [name+" a", name+" b"])
FR = lambda m: [f"Frame {s} {m}" for s in ("left","partition","right")]
plates = ["Side left","Partition","Side right"]; xs = ["12 mm","motor_w - 12 mm","total_l - 12 mm"]; ALL = ("-5 mm","total_l + 10 mm"); W = "Burner wall"
def row(h, name, fr, var, axis, fixed, start, length, n0, dn, bodies, stagger=False, vfun=None):
    q = f"ceil(({length}) / rivet_pitch)"; sp = f"(({length}) / {q})"; st = f"({start} + {sp} / 2)" if stagger else start; fs = []
    for j, fx in enumerate(fixed):
        u, v = vfun(st) if vfun else ((st, fx) if var == "u" else (fx, st)); fs.append(h.cyl(fr, f"{name} {j+1}", u, v, "rivet_hole", n0, dn, bodies))
    h.pat(fs, axis, q if stagger else q + " + 1", sp, name + " row")
