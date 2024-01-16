import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from PyQt5.QtGui import QPainter, QPolygonF, QColor, QBrush, QPen
from PyQt5.QtCore import Qt, QPointF, QObject, pyqtSignal, QTimer


class Communicate(QObject):
    update_visual = pyqtSignal(list, list)

class VisualDebug(QWidget):
    def __init__(self):
        super().__init__()
        self.area = []
        self.plants = []
        self.safe_border = 200
        self.initUI()


    def initUI(self):
        self.setGeometry(100, 100, 500+self.safe_border, 500+self.safe_border)
        self.setWindowTitle('Debug Visuel')

        self.show()

        # Mise a jour toute les 100 milisecondes de la zone de dessin
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(100)

    def paintEvent(self, event):
        self.drawArea()
        self.drawPlants()

    def drawPlants(self):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing) 

        painter.setPen(QPen(Qt.black, 1))
        for s, name, pos, r_i,r_p in self.plants:
            painter.setBrush(QBrush(QColor(255,0,0,75)))
            painter.drawEllipse(pos[0]-r_i, pos[1]-r_i, r_i*2, r_i*2)
            painter.setBrush(QBrush(QColor(0,0,255,75)))
            painter.drawEllipse(pos[0]-r_p, pos[1]-r_p, r_p*2, r_p*2)
            painter.setBrush(QBrush(QColor(255,187,0,75)))    
            painter.drawEllipse(pos[0]-5, pos[1]-5, 5*2, 5*2)
                        
        painter.end()

    def drawArea(self):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)  # Pour un rendu plus lisse

        # Dessiner un polygone
        poly = QPolygonF([QPointF(x, y) for x,y in self.area])
        painter.setBrush(QBrush(Qt.green))
        painter.setPen(QPen(Qt.black, 2))
        painter.drawPolygon(poly)
        painter.end()

    def updateContent(self, newArea, newPlants):
        # Mettre à jour le contenu de la fenêtre ici
        self.area = newArea
        self.plants = newPlants
        #self.update()  # Mettez à jour selon vos besoins
