def run(_context: str):
    d = design(); em = d.exportManager; print("step", em.execute(em.createSTEPExportOptions("@ROOT@/cad/spanferkelgrill_v2.step", d.rootComponent)), "tl", d.timeline.count)
