# Redraws the chain (base feature, not parametric) after changes to the sprockets or the motor position.
Z1, Z2, N, PITCH = 46, 16, 74, .9525   # spit sprocket, motor sprocket, links, pitch in cm
def run(_context: str):
    d = design(); D_ = next(c for c in d.allComponents if c.name == "Drive"); ev = lambda e: d.unitsManager.evaluateExpression(e, "cm")
    c1, c2 = (ev("spit_y"),ev("spit_z")), (ev("motor_y"),ev("motor_z")); r1, r2 = (PITCH/math.sin(math.pi/z)/2 for z in (Z1, Z2))
    D = math.dist(c1,c2); ph = math.atan2(c2[1]-c1[1],c2[0]-c1[0]); al = math.acos((r1-r2)/D); T = math.sqrt(D*D-(r1-r2)**2)
    pc = lambda c, r, t: (c[0]+r*math.cos(t), c[1]+r*math.sin(t)); seg = [r1*(2*math.pi-2*al), T, r2*2*al, T]; tot = sum(seg); print("pitch drawn mm", round(tot/N*10,3)); assert abs(tot/N-PITCH) < .02
    def at(q):
        if q < seg[0]: return pc(c1,r1,ph+al+q/r1)
        q -= seg[0]; a, b = pc(c1,r1,ph-al), pc(c2,r2,ph-al)
        if q < T: return tuple(a[k]+(b[k]-a[k])*q/T for k in (0,1))
        q -= T
        if q < seg[2]: return pc(c2,r2,ph-al+q/r2)
        q -= seg[2]; a, b = pc(c2,r2,ph+al), pc(c1,r1,ph+al); return tuple(a[k]+(b[k]-a[k])*q/T for k in (0,1))
    pts = [at(tot*k/N) for k in range(N)]; tm = adsk.fusion.TemporaryBRepManager.get(); vec = adsk.core.Vector3D.create; xc = 3.665; res = []; U = adsk.fusion.BooleanTypes.UnionBooleanType
    for par in (0,1):
        acc = None; off, th = (0.35,0.1) if par else (0.47,0.1)
        for k in range(par, N, 2):
            a, b = pts[k], pts[(k+1)%N]; L = math.dist(a,b); u = vec(0,(b[0]-a[0])/L,(b[1]-a[1])/L)
            for sg in (1,-1):
                x = xc+sg*(off+th/2); t = tm.createBox(adsk.core.OrientedBoundingBox3D.create(P(x,(a[0]+b[0])/2,(a[1]+b[1])/2),u,vec(1,0,0),L,th,0.6))
                for e in (a,b): tm.booleanOperation(t, tm.createCylinderOrCone(P(x-th/2,*e),0.36,P(x+th/2,*e),0.36), U)
                if acc: tm.booleanOperation(acc,t,U)
                else: acc = t
        res.append(acc)
    for k in range(N): tm.booleanOperation(res[0], tm.createCylinderOrCone(P(xc-0.6,*pts[k]),0.16,P(xc+0.6,*pts[k]),0.16), U)
    bf = next(b for b in D_.features.baseFeatures if b.name.startswith("Chain 06B-1")); src = {b.name: b for b in bf.sourceBodies} if hasattr(bf, "sourceBodies") else {b.name: b for b in bf.bodies}; print("replace", list(src))
    bf.startEdit()
    for t, b in zip(res, bf.sourceBodies if hasattr(bf, "sourceBodies") else bf.bodies): bf.updateBody(b, t)
    bf.finishEdit(); health(d)
    for b in D_.bRepBodies:
        if "hain" in b.name or "procket" in b.name: print(b.name, b.lumps.count, round(b.volume,2), [round(v*10,1) for v in (*b.boundingBox.minPoint.asArray(), *b.boundingBox.maxPoint.asArray())])
