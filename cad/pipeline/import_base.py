# Close all docs without saving, import clean baseline STEP to new document
for i in range(app.documents.count - 1, -1, -1):
    app.documents.item(i).close(False)
im = app.importManager
opts = im.createSTEPImportOptions("C:/Users/danu0/Downloads/26-27-BIOBUZZ/cad/STEP/project_hive_queen_robot.step")
d = im.importToNewDocument(opts)
d = app.activeDocument
des = adsk.fusion.Design.cast(d.products.itemByProductType("DesignProductType"))
result = {"doc": d.name, "type": des.designType, "top": [o.name for o in des.rootComponent.occurrences]}
