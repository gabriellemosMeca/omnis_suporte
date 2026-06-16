"""PyQt"""
import sys
from PySide6.QtGui import *
from omnis_gui import *
from PySide6.QtCore import QThread, Signal
from BANCO import FIREBASE_OMNIS, FIREBASE_SAIBOT, LOCAL
import time
from PySide6.QtWidgets import QAbstractItemView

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
        self.firebaseSaibot = FIREBASE_SAIBOT()
        time.sleep(1)
        self.listaMaq = self.firebaseSaibot.get_allMaq()
        self.maquinaAtual = ""
        self.fn_goHome()
        
        "===================================================================="
        "============================LOCAL================================"
        "===================================================================="
        self.db_local = LOCAL('local.db')
        "===================================================================="
        "============================MAIN APP================================"
        "===================================================================="
        self.cmbMaq.setCurrentText(self.listaMaq[0])
        self.cmbMaq.addItems(self.listaMaq)
        self.btnBuscar.clicked.connect(self.fn_busca)
        self.btn_home.clicked.connect(self.fn_goHome)
        self.botaoLateral['custos']['objeto'].clicked.connect(self.fn_custos)
        self.botaoLateral['produtos']['objeto'].clicked.connect(self.fn_produtos)
        self.botaoLateral['ultimasVendas']['objeto'].clicked.connect(self.fn_vendas)
        self.botaoLateral['estoqueAssis']['objeto'].clicked.connect(self.fn_estoque)
        self.btnSellPlus.clicked.connect(lambda : self.fnVendaQtd(1))
        self.btnSellMinus.clicked.connect(lambda : self.fnVendaQtd(-1))
        self.serie = "MAQ-M1C-000"
        self.qtdVenda = 0
        self.qtdVendaAnt = 0
        self.codigo = ""
        self.codigoAnterior = ""
        self.produtosVenda = {}
        self.btn_searchSell.clicked.connect(self.fnFilterSell)
        "TABELA PRODUTOS"
        self.produtosEstoque = self.db_local.getAll()
        self.cabecalhoProd = ['Código', 'Descrição', 'U.M', 'Tipo de produto', 'Ressuprimento', 'Custo Unitário']
        
        "TABELA VENDAS"
        self.produtoTemplate = {'codigo':"",'descricao':"","custo":0.0, "setor":"", "estoque":0}
        self.cabecalhoVendas = ["Selecione", "Código", "Descrição", "Custo", "Setor", "Estoque"]
        self.produtos = [] #Arruma os itens em uma lista de dicionários
        for produto in self.produtosEstoque:
            self.produtoTemplate = {'codigo':produto[0],
                                         'descricao':produto[1],
                                         'custo':produto[2],
                                         'setor':produto[3],
                                         'estoque':produto[4]}
            self.produtos.append(self.produtoTemplate)
            
        
        
        
        
        # Definindo a quantidade de linhas e colunas
        self.tableParts.setRowCount(len(self.produtos))
        self.tableParts.setColumnCount(len(self.cabecalhoProd))
        self.tableParts.setHorizontalHeaderLabels(self.cabecalhoProd)
        
        
        self.tableSell.setRowCount(len(self.produtos))
        self.tableSell.setColumnCount(len(self.cabecalhoProd))
        self.tableSell.setHorizontalHeaderLabels(self.cabecalhoVendas)
        
        self.fn_atualiza_tabelaEstoque()
        
        "===================================================================="
        "============================THREADS================================"
        "===================================================================="
        self.T_gui = Thread_updateGUI()
        self.T_gui.sinal.connect(self.fnt_updateGUI)
        self.T_gui.start()
        
        
        self.T_fireO = Thread_firebase()
        self.T_fireO.fnt_enviaVenda(self.produtoTemplate, self.serie)
        self.T_fireO.produtos.connect(self.fntGetProd)
        self.T_fireO.fnt_getVenda(self.serie)
        
        
        
        "desativa tabelas"
        self.fnDisableCell(self.tableSell)
        self.fnDisableCell(self.tableParts)
        
        
    "FUNÇÕES DA INTERFACE"
    def fnFilterSell(self):
        descricao = self.lineDesSell.text()
        codigoProd = self.linePrdSell.text()
        self.fnFilter(self.tableSell, codigoProd)
        
        
    def fnFilter(self, table, item):
        item_upper = item.upper()
        
        for i in range(table.rowCount()):
            encontrou = False
            for c in range(table.columnCount()):
                cell = table.item(i, c)
                
                if cell is not None:
                    if item_upper in cell.text().upper():
                        encontrou = True
                        break
            table.setRowHidden(i, not encontrou)
            
    def fnVendaQtd(self, n):
        self.qtdVenda += n
        if self.qtdVenda < 0:
            self.qtdVenda = 0
        
    def fntGetProd(self, prod):
        self.produtosVenda = prod
        
    def fnDisableCell(self, table):
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        
    def fn_atualiza_tabelaEstoque(self):
        k = 0
        for i, desc in enumerate(self.produtos):
            # self.cabecalhoProd = ['Código', 'Descrição', 'U.M', 'Tipo de produto', 'Ressuprimento', 'Custo Unitário']
            self.tableParts.setItem(k, 0, QTableWidgetItem(str(desc['codigo'])))
            self.tableParts.setItem(k, 1, QTableWidgetItem(str(desc['descricao'])))
            custo = f"{desc['custo']:.2f}"
            self.tableParts.setItem(k, 5, QTableWidgetItem(str(custo)))
            
            #Tabela de vendas
            self.tableSell.setItem(k, 1, QTableWidgetItem(str(desc['codigo'])))
            self.tableSell.setItem(k, 2, QTableWidgetItem(str(desc['descricao'])))
            self.tableSell.setItem(k, 3, QTableWidgetItem(str(custo)))
            self.tableSell.setItem(k, 4, QTableWidgetItem(str(desc['setor'])))
            self.tableSell.setItem(k, 5, QTableWidgetItem(str(desc['estoque'])))
            k += 1
    
    def fn_estoque(self):
        self.stackedWidget.setCurrentIndex(self.pagEstoque)
        
    def fn_vendas(self):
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
            
        "atualização da gui da tabela com base na matriz"
        if self.qtdVendaAnt != self.qtdVenda:
            self.lineQtdSell.setText(str(self.qtdVenda))
        linha = self.tableSell.currentRow()
        # self.cabecalhoVendas = ["Selecione", "Código", "Descrição", "Custo", "Setor", "Estoque"]
        custo = 0
        custoTotal = 0
        try:
            self.codigo = self.tableSell.item(linha, 1).text()
            custo = float(self.tableSell.item(linha, 3).text())
            if self.lineQtdSell.text():
                custoTotal = custo *  int(self.lineQtdSell.text())
        except AttributeError:
            pass
        self.frmSell.setVisible(self.codigo not in [None, ""]) 
        self.lblCodeSell.setText(self.codigo)
        custoTotal = f"{(custoTotal):.2f}"
        self.lbl_custo_totalSell.setText(f"R${custoTotal}")
        
        if self.codigo != self.codigoAnterior:
            self.qtdVenda = 0
        self.codigoAnterior = self.codigo
        self.qtdVendaAnt = self.qtdVenda
        
class Thread_updateGUI(QThread):
    sinal = Signal(int)
    def __init__(self):
        super().__init__()

    def run(self):
        while True:
            time.sleep(0.1)
            self.sinal.emit(1)


class Thread_firebase(QThread):
    sinal = Signal(str)
    produtos = Signal(dict)

    def __init__(self):
        super().__init__()
        self.firebase = FIREBASE_OMNIS()
        
        # Variáveis internas para controle de estado
        self.acao = None
        self.dados = {}
        self.serie = ""

    def fnt_enviaVenda(self, dados, serie):
        self.acao = "send"
        self.dados = dados
        self.serie = serie
        self.start() 

    def fnt_getVenda(self, serie):
        self.acao = "get"
        self.serie = serie
        self.start() 

    def run(self):
        try:
            if self.acao == "send":
                self.firebase.fn_addProd(serie=self.serie, dados=self.dados)
                self.sinal.emit("enviou com sucesso")

            elif self.acao == "get":
                resultado = self.firebase.fn_getProd(self.serie)
                
                if resultado:
                    self.produtos.emit(resultado)
                else:
                    self.produtos.emit({}) 
                    
        except Exception as e:
            self.sinal.emit(f"Erro na operação: {e}")
        
    
    
def main():
    app = QApplication(sys.argv)
    
    # CORREÇÃO AQUI: Guardando a janela em uma variável para mantê-la viva na memória
    window = OMNIS()
    window.show() 
    
    sys.exit(app.exec())

if __name__ == '__main__':
    main()