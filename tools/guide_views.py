def run(_context: str):
    d = design(); vp = app.activeViewport; O_ = list(d.rootComponent.occurrences); H = next(o for o in O_ if o.component.name == "Housing"); HB = list(H.component.bRepBodies)
    items = O_+HB; st0 = [x.isLightBulbOn for x in items]; on = [a for a in d.analyses if a.isLightBulbOn]; cam0 = vp.camera; app.userInterface.activeSelections.clear()
    def shot(fn, eye, tgt, occs, bods):
        for o in O_:
            w = o == H or occs == "*" and "Piglet" not in o.component.name or occs == "**" or (occs not in ("*","**") and o.component.name.startswith(tuple(occs)))
            if o.isLightBulbOn != w: o.isLightBulbOn = w
        for b in HB:
            w = b.name not in bods[1:] if bods and bods[0] == "-" else b.name.startswith(tuple(bods)) if bods else False
            if b.isLightBulbOn != w: b.isLightBulbOn = w
        for _ in range(2):
            cam = vp.camera; cam.isSmoothTransition = False; cam.cameraType = adsk.core.CameraTypes.PerspectiveCameraType; cam.target = P(*tgt); cam.eye = P(*eye); cam.upVector = adsk.core.Vector3D.create(0,0,1); cam.isFitView = False; vp.camera = cam; adsk.doEvents(); vp.refresh()
        op = adsk.core.SaveImageFileOptions.create(f"/path/to/project/tools/work/guide/{fn}.png"); op.width = 1600; op.height = 1000; op.isBackgroundTransparent = True; op.isAntiAliased = True; vp.saveAsImageFileWithOptions(op)
    F1 = ["Frame ","Bearing carrier"]; F2 = F1+["Rail "]; F3 = F2+["Partition","Side right","Rear panel","Burner wall","Stiffener rear","Stiffener slope"]; low = ["Levelling","Side sheets","Compartment"]; DR = low+["Drive","Motor heat shield"]; EL = DR+["Chamber light","Mains","Controls"]
    LEFT = ["-","Side left","Control panel","Front hem","Top","Angle hem motor","Angle hem chamber","Stiffener roof chamber"]
    try:
        for a in on: a.isLightBulbOn = False
        shot("view_fr",(221.0, -213.0, 112.75),(76, 27, 24),"**",["-"]); shot("view_rr",(222.03, 267.27, 131.73),(76.0, 29.0, 19.0),"**",["-"]); shot("view_rl",(-75.25, 267.75, 132.0),(76, 29, 22),"**",["-"]); shot("view_front",(76.0, -266.56, 32.6),(76, 28, 27),"**",["-"]); shot("view_left",(-180.0, 28.5, 33.2),(0, 28.5, 26),"**",["-"]); shot("view_top",(76.0, 27.87, 332.8),(76, 28, 26),"**",["-"])
    finally:
        for x, v in zip(items, st0):
            if x.isLightBulbOn != v: x.isLightBulbOn = v
        for a in on: a.isLightBulbOn = True
        cam0.isSmoothTransition = False; vp.camera = cam0; vp.refresh()
    print("restored", [x.isLightBulbOn for x in items] == st0, "tl", d.timeline.count)
