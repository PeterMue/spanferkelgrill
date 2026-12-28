# Writes cad/spanferkelgrill_v2.f3d without CAM data, which would contain local paths. Works on a temporary copy, the open document keeps its CAM.
def run(_context: str):
    import adsk.cam
    src = app.activeDocument; design(); n0 = app.documents.count; im = app.importManager
    x = im.importToNewDocument(im.createFusionArchiveImportOptions("@ROOT@/tools/work/full.f3d")); adsk.doEvents(); assert x and x != src and app.documents.count == n0+1
    try:
        x.activate(); adsk.doEvents(); p = [q for q in x.products if q.productType == "CAMProductType"]
        if p:
            c = adsk.cam.CAM.cast(p[0])
            for L in (c.ncPrograms, c.setups, c.manufacturingModels):
                for q in list(L): q.deleteMe()
        d = adsk.fusion.Design.cast(x.products.itemByProductType("DesignProductType")); health(d); em = d.exportManager
        print("f3d without CAM", em.execute(em.createFusionArchiveExportOptions("@ROOT@/cad/spanferkelgrill_v2.f3d", d.rootComponent)))
    finally:
        x.close(False); adsk.doEvents(); src.activate(); adsk.doEvents(); print("active", app.activeDocument.name, "docs", app.documents.count == n0)
