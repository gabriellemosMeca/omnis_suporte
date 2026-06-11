"""PyQt"""
import sys
from PySide6.QtGui import *
from omnis_gui import *
from PySide6.QtCore import QThread, Signal
from BANCO import FIREBASE_OMNIS, FIREBASE_SAIBOT
import time

""" MAIN
-------------------------------
"""

class OMNIS(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.frmLateral.setVisible(False)
        
        "ATRIBUTOS"
        k = 0
        self.pagHome = k
        k += 1
        self.pagProd = k
        k += 1
        self.pagCusto = k
        k += 1
        self.pagUltVendas = k
        k += 1
        self.pagEstoque = k
        "STYLE SHEET"
        self.branco = 'background-color: rgb(239, 239, 239);'
        self.normal = 'background-color: rgb(106, 108, 127);'
        
        
        "BOTOES"
        self.botaoLateral = {'produtos':{'objeto':self.btnProdutos,
                                         'img':'border-image: url(:/icons/caixas.png);',
                                         'id':self.pagProd},
                             'custos':{'objeto':self.btnAnaliseCusto,
                                       'img':'border-image: url(:/icons/dolar.png);',
                                       'id':self.pagCusto},
                             'ultimasVendas': {'objeto':self.btnUltimasVendas,
                                               'img':'border-image: url(:/icons/vendendo.png);',
                                               'id': self.pagUltVendas},
                             'estoqueAssis':{'objeto':self.btnEstoqueAssis,
                                             'img':'border-image: url(:/icons/caixa-aberta.png);',
                                             'id':self.pagEstoque}}
        
        
        "===================================================================="
        "============================FIREBASE================================"
        "===================================================================="
        self.firebase = FIREBASE_OMNIS()
        self.firebaseSaibot = FIREBASE_SAIBOT()
        time.sleep(1)
        self.listaMaq = self.firebaseSaibot.get_allMaq()
        self.maquinaAtual = ""
        self.fn_goHome()
        "===================================================================="
        "============================MAIN APP================================"
        "===================================================================="
        self.cmbMaq.setCurrentText(self.listaMaq[0])
        self.cmbMaq.addItems(self.listaMaq)
        self.btnBuscar.clicked.connect(self.fn_busca)
        self.btn_home.clicked.connect(self.fn_goHome)
        self.botaoLateral['custos']['objeto'].clicked.connect(self.fn_custos)
        self.botaoLateral['produtos']['objeto'].clicked.connect(self.fn_produtos)
        self.botaoLateral['ultimasVendas']['objeto'].clicked.connect(self.fn_ultVendas)
        self.botaoLateral['estoqueAssis']['objeto'].clicked.connect(self.fn_estoque)
        "===================================================================="
        "============================THREADS================================"
        "===================================================================="
        self.T_gui = Thread_updateGUI()
        self.T_gui.sinal.connect(self.fnt_updateGUI)
        self.T_gui.start()
        
    "FUNÇÕES DA INTERFACE"
    def fn_estoque(self):
        self.stackedWidget.setCurrentIndex(self.pagEstoque)
        
    def fn_ultVendas(self):
        self.stackedWidget.setCurrentIndex(self.pagUltVendas)
        
    def fn_produtos(self):
        self.stackedWidget.setCurrentIndex(self.pagProd)
    def fn_custos(self):
        self.stackedWidget.setCurrentIndex(self.pagCusto)
        
    def fn_busca(self):
        self.maquinaAtual = self.cmbMaq.currentText()
        
        self.stackedWidget.setCurrentIndex(self.pagProd)
    def fn_goHome(self):
        self.stackedWidget.setCurrentIndex(self.pagHome)
        
    def fnt_updateGUI(self, n):
        if self.stackedWidget.currentIndex() != self.pagHome:
            if not self.frmLateral.isVisible():
                self.frmLateral.setVisible(True)
        else:
            if self.frmLateral.isVisible():
                self.frmLateral.setVisible(False)
        
        
        for funcao, desc in self.botaoLateral.items():
            if desc['id'] == self.stackedWidget.currentIndex():
                estilo = self.botaoLateral[funcao]['img'] + self.branco
            else:
                estilo = self.botaoLateral[funcao]['img'] + self.normal
            self.botaoLateral[funcao]['objeto'].setStyleSheet(estilo)

class Thread_updateGUI(QThread):
    sinal = Signal(int)
    def __init__(self):
        super().__init__()

    def run(self):
        while True:
            time.sleep(0.1)
            self.sinal.emit(1)


def main():
    app = QApplication(sys.argv)
    
    # CORREÇÃO AQUI: Guardando a janela em uma variável para mantê-la viva na memória
    window = OMNIS()
    window.show() 
    
    sys.exit(app.exec())

if __name__ == '__main__':
    main()