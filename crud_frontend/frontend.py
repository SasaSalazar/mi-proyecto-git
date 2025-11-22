from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMainWindow, QApplication, QTableWidgetItem
import sys
import requests

class VentanaUsuarios(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("usuarios.ui", self)

        # Conexiones correctas
        self.pushButton.clicked.connect(self.agregar_usuario)        # Añadir
        self.pushButton_3.clicked.connect(self.editar_usuario)       # Editar
        self.pushButton_2.clicked.connect(self.eliminar_usuario)     # Eliminar

        # Detectar selección de fila
        self.tableWidget.itemSelectionChanged.connect(self.cargar_campos)

        # Cargar tabla al iniciar
        self.cargar_tabla()

    # ============================================================
    #                 LISTAR / CARGAR TABLA
    # ============================================================
    def cargar_tabla(self):
        url = "http://127.0.0.1:8000/api/usuarios/"
        respuesta = requests.get(url).json()

        self.tableWidget.setRowCount(len(respuesta))
        self.tableWidget.setColumnCount(6)

        for fila, usuario in enumerate(respuesta):
            self.tableWidget.setItem(fila, 0, QTableWidgetItem(str(usuario["id"])))
            self.tableWidget.setItem(fila, 1, QTableWidgetItem(usuario["nombre"]))
            self.tableWidget.setItem(fila, 2, QTableWidgetItem(usuario["correo"]))
            self.tableWidget.setItem(fila, 3, QTableWidgetItem(usuario["telefono"]))
            self.tableWidget.setItem(fila, 4, QTableWidgetItem(usuario["carrera"]))
            self.tableWidget.setItem(fila, 5, QTableWidgetItem(usuario["materia"]))

    # ============================================================
    #                  AL SELECCIONAR UNA FILA
    # ============================================================
    def cargar_campos(self):
        fila = self.tableWidget.currentRow()
        if fila < 0:
            return

        self.lineEdit_6.setText(self.tableWidget.item(fila, 0).text())  # ID
        self.lineEdit.setText(self.tableWidget.item(fila, 1).text())     # Nombre
        self.lineEdit_2.setText(self.tableWidget.item(fila, 2).text())   # Correo
        self.lineEdit_3.setText(self.tableWidget.item(fila, 3).text())   # Tel
        self.lineEdit_4.setText(self.tableWidget.item(fila, 4).text())   # Carrera
        self.lineEdit_5.setText(self.tableWidget.item(fila, 5).text())   # Materia

    # ============================================================
    #                      AGREGAR
    # ============================================================
    def agregar_usuario(self):
        datos = {
            "nombre": self.lineEdit.text(),
            "correo": self.lineEdit_2.text(),
            "telefono": self.lineEdit_3.text(),
            "carrera": self.lineEdit_4.text(),
            "materia": self.lineEdit_5.text(),
        }

        requests.post("http://127.0.0.1:8000/api/usuarios/", json=datos)
        self.cargar_tabla()

    # ============================================================
    #                      EDITAR
    # ============================================================
    def editar_usuario(self):
        fila = self.tableWidget.currentRow()
        if fila < 0:
            QtWidgets.QMessageBox.warning(self, "Error", "Seleccione una fila")
            return

        codigo = self.tableWidget.item(fila, 0).text()

        datos = {
            "nombre": self.lineEdit.text(),
            "correo": self.lineEdit_2.text(),
            "telefono": self.lineEdit_3.text(),
            "carrera": self.lineEdit_4.text(),
            "materia": self.lineEdit_5.text(),
        }

        requests.put(f"http://127.0.0.1:8000/api/usuarios/{codigo}/", json=datos)
        self.cargar_tabla()

    # ============================================================
    #                      ELIMINAR
    # ============================================================
    def eliminar_usuario(self):
        fila = self.tableWidget.currentRow()
        if fila < 0:
            QtWidgets.QMessageBox.warning(self, "Error", "Seleccione una fila")
            return

        codigo = self.tableWidget.item(fila, 0).text()

        requests.delete(f"http://127.0.0.1:8000/api/usuarios/{codigo}/")
        self.cargar_tabla()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaUsuarios()
    ventana.show()
    sys.exit(app.exec_())

