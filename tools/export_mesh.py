def run(_context: str):
    import json, array
    d = design(); out = []; path = "/path/to/project/tools/work/render/"; blob = open(path+"mesh.bin","wb"); tot = 0
    for o in d.rootComponent.occurrences:
        m = o.transform2.asArray(); cn = o.component.name
        for b in o.component.bRepBodies:
            c = b.meshManager.createMeshCalculator(); c.surfaceTolerance = .012 if "hain" not in b.name else .03; r = c.calculate(); v = r.nodeCoordinatesAsFloat; w = array.array("f")
            for i in range(0, len(v), 3):
                x, y, z = v[i:i+3]; w.extend((m[0]*x+m[1]*y+m[2]*z+m[3], m[4]*x+m[5]*y+m[6]*z+m[7], m[8]*x+m[9]*y+m[10]*z+m[11]))
            ix = array.array("i", r.nodeIndices); w.tofile(blob); ix.tofile(blob); out.append([cn, b.name, len(w), len(ix), b.appearance.name if b.appearance else ""]); tot += len(ix)//3
    blob.close(); json.dump(out, open(path+"mesh.json","w")); print("bodies", len(out), "triangles", tot, "tl", d.timeline.count)
