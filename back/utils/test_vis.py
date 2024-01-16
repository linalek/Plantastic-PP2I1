from visualisation import *
import time

app = QApplication(sys.argv)
window = VisualDebug()
comm = Communicate()
comm.update_visual.connect(window.updateContent)

i = 0
def emit_update():
    global i
    comm.update_visual.emit([[0+i%500, 0], [100+i%500, 0], [100,100], [0,100]], [(1, "nom 1", [1, 2]), (2, "nom bis", [3, 4])])
    i += 10
    
timer = QTimer()
timer.timeout.connect(emit_update)
timer.start(100)  # Émet un signal toutes les 100 ms

sys.exit(app.exec_())

