from qgis.gui import QgsMapTool, QgsMapToolEmitPoint
from qgis.core import QgsProject, QgsPointXY, QgsVertexId, Qgis
from qgis.PyQt.QtCore import Qt

class OutilSommetInteractif(QgsMapTool):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.canvas = canvas
        # On force le curseur en croix pour montrer que l'outil est actif
        self.setCursor(Qt.CrossCursor)

    def canvasReleaseEvent(self, event):
        # 1. Vérifier qu'une couche vectorielle est active et modifiable
        layer = iface.activeLayer()
        if not layer or not layer.isEditable():
            iface.messageBar().pushMessage("Attention", "Activez le mode édition sur la couche !", level=Qgis.Warning)
            return

        # 2. Récupérer l'entité sélectionnée par l'utilisateur
        selected_features = list(layer.getSelectedFeatures())
        if not selected_features:
            iface.messageBar().pushMessage("Info", "Veuillez d'abord sélectionner un arrondissement avec l'outil de sélection classique.", level=Qgis.Info)
            return
        
        feature = selected_features[0]
        geom = feature.geometry()

        # 3. Récupérer les coordonnées du clic de la souris
        point_clique = self.toMapCoordinates(event.pos())

        # --- CLIC GAUCHE : AJOUT DE SOMMET ---
        if event.button() == Qt.LeftButton:
            # On cherche le segment le plus proche du clic pour y insérer le point
            distance, sommet_proche, sommet_id, right_left = geom.closestSegmentWithContext(point_clique)
            
            # Application de l'insertion topologique
            success = layer.insertVertex(point_clique.x(), point_clique.y(), feature.id(), sommet_id)
            if success:
                iface.messageBar().pushMessage("Succès", "Sommet inséré !", level=Qgis.Success, duration=1)

        # --- CLIC DROIT : SUPPRESSION DE SOMMET ---
        elif event.button() == Qt.RightButton:
            # On cherche le sommet existant le plus proche du clic
            point_sommet, sommet_id, distance, before, after = geom.closestVertex(point_clique)
            
            # On définit un seuil de tolérance (ex: 20 mètres) pour éviter de supprimer par erreur
            if distance < 20: 
                success = layer.deleteVertex(feature.id(), sommet_id)
                if success:
                    iface.messageBar().pushMessage("Succès", f"Sommet n°{sommet_id} supprimé !", level=Qgis.Success, duration=1)
            else:
                iface.messageBar().pushMessage("Aide", "Cliquez plus près d'un sommet existant pour le supprimer.", level=Qgis.Info)

        # 4. Rafraîchir la vue
        layer.triggerRepaint()
        self.canvas.refresh()

# --- ACTIVATION DE L'OUTIL ---
# 1. Instanciation de notre outil personnalisé
canvas = iface.mapCanvas()
mon_outil = OutilSommetInteractif(canvas)

# 2. On donne l'ordre à QGIS d'utiliser cet outil sur la carte
canvas.setMapTool(mon_outil)
print("🎯 Outil interactif activé ! Clic gauche = Ajouter, Clic droit = Supprimer (Proche).")
