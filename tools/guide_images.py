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
        shot("cover",(-40,-190,95),(76,25,20),"**",["-"]); shot("s1",(-70,-180,120),(74,28,24),[],F1); shot("s2",(-60,-180,110),(74,28,16),low,F2); shot("s3",(-50,-185,110),(74,28,20),low,F3)
        shot("s4",(-75,-70,75),(16,28,22),DR,LEFT); shot("s5",(-90,-8,48),(8,31,24),EL,LEFT); shot("s6",(170,200,130),(80,42,30),EL+["Burner","Gas"],LEFT)
        shot("s7",(110,-120,-5),(80,28,45),low+["Burner","Heat shield"],["-","Side left","Control panel"]); shot("s8",(10,-130,85),(82,24,26),["Spit"],[]); shot("s9",(-40,-190,95),(76,25,20),"*",["-"])
        shot("handle",(-26,2,17),(0,15,2.5),["Folding"],["Side left","Frame left"]); shot("light",(-28,-28,62),(13,12,45),["Chamber","Motor heat"],["Partition","Frame partition"])
    finally:
        for x, v in zip(items, st0):
            if x.isLightBulbOn != v: x.isLightBulbOn = v
        for a in on: a.isLightBulbOn = True
        cam0.isSmoothTransition = False; vp.camera = cam0; vp.refresh()
    print("restored", [x.isLightBulbOn for x in items] == st0, "tl", d.timeline.count)
