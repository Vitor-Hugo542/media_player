import sys
from PySide6.QtWidgets import QApplication, QMainWindow

# Criar a aplicação
app = QApplication(sys.argv)

# Criar janela principal
janela = QMainWindow()
janela.setWindowTitle("Minha Primeira Janela no PySide6")
janela.resize(600, 400)
janela.show()

# Iniciar o loop de eventos (A aplicação fica viva aqui)
sys.exit(app.exec_())