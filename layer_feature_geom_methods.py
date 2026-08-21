import os

path = r"C:\Users\harou\projects\plugins_qgis_learning"
uri = os.path.join(path, 'metropole-de-lyon_adr_voie_lieu.adrarrond')

project = QgsProject.instance()
project.removeAllMapLayers()
shp = iface.addVectorLayer(uri, 'adr_voie_lieu_adrarrond', 'ogr')
shp.setName("arrondissements")
layer = iface.activeLayer()
layer.selectByIds([0])
#print(shp.extent().toString())
#print([f.name() for f in shp.fields()])

if not layer.isEditable():
    layer.startEditing()

feature = layer.selectedFeatures()[0]
geom = feature.geometry()
premier_point = geom.vertexAt(0)
nouveau_x = premier_point.x() + 100
nouveau_y = premier_point.y() + 100

vertex_id = QgsVertexId(0, 0, 1)

#success = layer.insertVertex(nouveau_x, nouveau_y, feature.id(), 1)
#success = layer.deleteVertex(1)
#if success:
#    layer.triggerRepaint()
#    iface.mapCanvas().refresh()
#else:
#    print("❌ Échec de l'insertion du sommet. Vérifiez la géométrie.")
print(len([QgsPointXY(v) for v in geom.vertices()]))
#print([QgsPointXY(v) for v in geom.vertices()])
#help(shp.startEditing)
#print(dir(layer))
#print(dir(feature))
print(dir(geom))
help(geom.closestSegmentWithContext)
#iface.showAttributeTable(shp)