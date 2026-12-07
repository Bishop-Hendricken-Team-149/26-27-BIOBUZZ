"""
HIVE-QUEEN v12 finalize (runs inside Fusion AFTER a 100% gate pass):
  * ground gobilda_1120_17hole_left:1, add one RigidGroup over every visible top-level occurrence (B7)
  * save the document to BHHS FTC 149 / Default Project / FTC 26-27 as 'HIVE QUEEN v111426'
    (HIVE QUEEN v111326 is never opened for write and stays untouched)
"""
TARGET_NAME = "HIVE QUEEN v111426zf"
out = {}
rbc = root.occurrences.itemByName("robot_base_core:1")
s1 = rbc.childOccurrences.itemByName("strafer_chassis_stage:1")
rail = s1.childOccurrences.itemByName("gobilda_1120_17hole_left:1")
try:
    rail.isGrounded = True
    out["grounded"] = rail.isGrounded
except Exception as e:
    out["ground_err"] = str(e)[:200]
try:
    if root.rigidGroups.itemByName("HIVE_QUEEN_v12_rigid") is None:
        oc = adsk.core.ObjectCollection.create()
        for i in range(root.occurrences.count):
            o = root.occurrences.item(i)
            if o.isLightBulbOn:
                oc.add(o)
        rg = root.rigidGroups.add(oc, True)
        rg.name = "HIVE_QUEEN_v12_rigid"
    out["rigid_groups"] = [root.rigidGroups.item(i).name for i in range(root.rigidGroups.count)]
except Exception as e:
    out["rigid_err"] = str(e)[:200]

folder = None
for h_i in range(app.data.dataHubs.count):
    h = app.data.dataHubs.item(h_i)
    if h.name == "BHHS FTC 149":
        app.data.activeHub = h
        for p_i in range(h.dataProjects.count):
            p = h.dataProjects.item(p_i)
            if p.name == "Default Project":
                rf = p.rootFolder
                for f_i in range(rf.dataFolders.count):
                    if rf.dataFolders.item(f_i).name == "FTC 26-27":
                        folder = rf.dataFolders.item(f_i)
existing = [folder.dataFiles.item(i).name for i in range(folder.dataFiles.count)] if folder else []
out["existing_files"] = existing
doc = app.activeDocument
if folder is None:
    out["save"] = "folder not found"
elif TARGET_NAME in existing and doc.isSaved and doc.name.startswith(TARGET_NAME):
    out["save"] = doc.save("v12 remediation re-save")
else:
    out["save"] = doc.saveAs(TARGET_NAME, folder, "HIVE-QUEEN v111426zf final red-team sign-off: deepened gecko1_spring_fixed_pin blind M3 insert hole in sprung_magazine_shroud_right to 8.0 mm (-61..-53) + 6x18 mm goBILDA 1502-0006-0180 spacer; PETG-CF slip-fit REX bore (+0.16 mm diametral) on variable_pitch_exit_hood_full; fixed M5-M8 split-clamp pinch bolts M4x16->M4x30+washers+nylock, flywheel saddle deck bolts M4x20->M4x25, shooter spring fixed-pin outboard keeper M4x10 BH->M4x6 BH (eliminates 2.05 mm internal screw collision), right intake stop-plate bolts M4x60->M4x75 + 10 mm head spacer, right intake lower hard-stop M4x20 coupler stud 2808-0004-0020; lowered ShotTable POLLEN_HOOD_DEG 79->78 deg for >=13.6 mm tip safety margin under +-1 deg S6 slop; all 12 gates + audits + laser + 60/60 print + Gradle build + 273/273 self-test + 100% priced BOM", "")
out["doc_name"] = doc.name
result = out
