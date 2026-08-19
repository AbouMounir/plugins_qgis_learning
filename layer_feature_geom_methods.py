import os

uri = os.path.join(os.path.expanduser('~'), 'Downloads', 'metropole-de-lyon_adr_voie_lieu.adrarrond')

project = QgsProject.instance()
project.removeAllMapLayers()
shp = iface.addVectorLayer(uri, 'adr_voie_lieu_adrarrond', 'ogr')
shp.setName("arrondissements")

print(shp.extent().toString())
print([f.name() for f in shp.fields()])
shp.startEditing()
shp.selectByIds([2])
layer = iface.activeLayer()
feature = layer.selectedFeatures()[0]
geom = feature.geometry()

#print([QgsPointXY(v) for v in geom.vertices()])
#help(shp.startEditing)
#print(dir(shp))
#print(dir(feature))
print(dir(geom))
#help(geom.vertices)
#iface.showAttributeTable(shp)