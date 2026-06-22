# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'omnis_gui.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGroupBox,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QPushButton, QSizePolicy,
    QStackedWidget, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)
import resourceOMNIS_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1292, 829)
        MainWindow.setStyleSheet(u"/* --- CONFIGURA\u00c7\u00c3O GERAL --- */\n"
"QMainWindow {\n"
"    background-color: #1e222b; /* Fundo grafite escuro industrial */\n"
"    color: #f5f5f5;\n"
"    font-family: \"Segoe UI\", Arial, sans-serif;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"/* --- BOT\u00d5ES LATERAIS (1, 2, 3, Home) --- */\n"
"/* Supondo que sejam QPushButtons */\n"
"QPushButton {\n"
"    background-color: #282c34;\n"
"    color: #dcdcdc;\n"
"    border: 1px solid #3f4451;\n"
"    border-radius: 4px;\n"
"    padding: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #353b45;\n"
"    border: 1px solid #007acc; /* Azul realce t\u00e9cnico */\n"
"    color: #ffffff;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #007acc;\n"
"    color: #ffffff;\n"
"}\n"
"\n"
"/* Bot\u00e3o de \"Home\" ou de destaque com estilo diferente */\n"
"QPushButton#home_btn {\n"
"    background-color: #21252b;\n"
"    border: 1px solid #4b5263;\n"
"    color: #5c6370;\n"
"}\n"
"\n"
"/* --- BOT\u00d5ES D"
                        "E A\u00c7\u00c3O (Cadastrar Itens, Buscar) --- */\n"
"/* Se quiser destacar os bot\u00f5es de a\u00e7\u00e3o do menu principal */\n"
"QPushButton:text(\"CADASTRAR ITENS\"), QPushButton:text(\"BUSCAR\") {\n"
"    background-color: #007acc;\n"
"    color: white;\n"
"    border: none;\n"
"    font-size: 14px;\n"
"    letter-spacing: 1px;\n"
"}\n"
"\n"
"QPushButton:text(\"CADASTRAR ITENS\"):hover, QPushButton:text(\"BUSCAR\"):hover {\n"
"    background-color: #0098ff;\n"
"}\n"
"\n"
"/* --- COMBO BOX (Escolha a M\u00e1quina) --- */\n"
"QComboBox {\n"
"    background-color: #282c34;\n"
"    border: 1px solid #4b5263;\n"
"    border-radius: 4px;\n"
"    padding: 6px 12px;\n"
"    color: #ffffff;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    border: 1px solid #007acc;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 25px;\n"
"    border-left-width: 1px;\n"
"    border-left-color: #4b5263;\n"
"    border-left-style: soli"
                        "d;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #21252b;\n"
"    color: #ffffff;\n"
"    selection-background-color: #007acc;\n"
"    border: 1px solid #4b5263;\n"
"}\n"
"\n"
"/* --- TEXTOS E LABELS --- */\n"
"QLabel {\n"
"    color: #abb2bf;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"/* T\u00edtulo principal (\"ESCOLHA A M\u00c1QUINA\") */\n"
"QLabel#label_titulo {\n"
"    color: #ffffff;\n"
"    font-size: 16px;\n"
"    font-weight: bold;\n"
"    letter-spacing: 1px;\n"
"}\n"
"\n"
"/* Texto de descri\u00e7\u00e3o da assist\u00eancia */\n"
"QLabel#label_desc {\n"
"    color: #9da5b4;\n"
"    line-height: 150%;\n"
"}\n"
"\n"
"/* --- TABELAS / LISTAS (Caso use na segunda tela) --- */\n"
"QTableView, QTableWidget {\n"
"    background-color: #21252b;\n"
"    border: 1px solid #3e4451;\n"
"    gridline-color: #282c34;\n"
"    color: #f5f5f5;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #282c34;\n"
"    color: #abb2bf;\n"
"    padding: 6px;\n"
"    border: 1px solid #3e4451"
                        ";\n"
"    font-weight: bold;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(70, 0, 1210, 800))
        self.stackedWidget.setStyleSheet(u"/* Garante que o fundo das p\u00e1ginas da Stacked Widget seja uniforme */\n"
"QStackedWidget {\n"
"    background-color: #1e222b;\n"
"}\n"
"\n"
"/* Estiliza\u00e7\u00e3o completa do QComboBox para sumir com o branco */\n"
"QComboBox {\n"
"    background-color: #282c34;\n"
"    border: 1px solid #4b5263;\n"
"    border-radius: 4px;\n"
"    padding: 6px 12px;\n"
"    color: #ffffff;\n"
"    font-size: 14px;\n"
"    min-height: 25px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    border: 1px solid #007acc;\n"
"}\n"
"\n"
"/* Seta do Combobox */\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: padding;\n"
"    subcontrol-position: top right;\n"
"    width: 25px;\n"
"    border-left: 1px solid #4b5263;\n"
"}\n"
"\n"
"/* Lista suspensa do Combobox */\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #282c34;\n"
"    color: #ffffff;\n"
"    selection-background-color: #007acc;\n"
"    selection-color: #ffffff;\n"
"    border: 1px solid #4b5263;\n"
"}\n"
"\n"
"/* Texto explicativo da direita - dar um tom mais"
                        " suave (cinza industrial) */\n"
"QLabel {\n"
"    color: #abb2bf;\n"
"}")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.frame = QFrame(self.page)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(30, 130, 431, 511))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.cmbMaq = QComboBox(self.frame)
        self.cmbMaq.setObjectName(u"cmbMaq")
        self.cmbMaq.setGeometry(QRect(20, 80, 401, 51))
        self.btnBuscar = QPushButton(self.frame)
        self.btnBuscar.setObjectName(u"btnBuscar")
        self.btnBuscar.setGeometry(QRect(220, 440, 161, 51))
        self.btnCad = QPushButton(self.frame)
        self.btnCad.setObjectName(u"btnCad")
        self.btnCad.setGeometry(QRect(40, 440, 161, 51))
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(20, 30, 400, 40))
        self.label.setAlignment(Qt.AlignCenter)
        self.label_2 = QLabel(self.page)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(540, 70, 601, 611))
        self.label_2.setWordWrap(True)
        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.tableParts = QTableWidget(self.page_2)
        self.tableParts.setObjectName(u"tableParts")
        self.tableParts.setGeometry(QRect(15, 10, 1200, 401))
        self.tableParts.setStyleSheet(u"/* --- ESTILIZA\u00c7\u00c3O DA TABELA (QTableView / QTableWidget) --- */\n"
"QTableView, QTableWidget {\n"
"    background-color: #1e222b;          /* Fundo igual ao da janela */\n"
"    color: #dcdcdc;                     /* Texto claro de alta legibilidade */\n"
"    gridline-color: #2d3139;            /* Linhas da grade sutis, sem agredir os olhos */\n"
"    border: 1px solid #2d3139;          /* Borda externa da tabela */\n"
"    border-radius: 4px;\n"
"    selection-background-color: #2a3f54; /* Fundo azul-acinzentado escuro para o item selecionado */\n"
"    selection-color: #ffffff;           /* Texto do item selecionado */\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"/* Estilo de cada c\u00e9lula/item da tabela */\n"
"QTableView::item, QTableWidget::item {\n"
"    padding: 6px;                       /* Espa\u00e7amento interno para o operador clicar f\u00e1cil */\n"
"    border-bottom: 1px solid #2d3139;   /* Divis\u00f3ria sutil entre linhas */\n"
"}\n"
"\n"
"/* Efeito de passar o mouse por cima da linha "
                        "(Hover) */\n"
"QTableView::item:hover, QTableWidget::item:hover {\n"
"    background-color: #282c34;          /* Destaque suave ao passar o cursor */\n"
"    color: #ffffff;\n"
"}\n"
"\n"
"/* --- CABE\u00c7ALHO DA TABELA (Colunas e Linhas) --- */\n"
"QHeaderView::section {\n"
"    background-color: #21252b;          /* Fundo ligeiramente mais escuro para o cabe\u00e7alho */\n"
"    color: #abb2bf;                     /* Texto cinza claro t\u00e9cnico */\n"
"    padding: 8px;                       /* Cabe\u00e7alhos ligeiramente mais altos */\n"
"    font-weight: bold;                  /* Texto em negrito */\n"
"    border: 1px solid #181a1f;          /* Bordas separadoras dos t\u00edtulos */\n"
"    font-size: 12px;\n"
"}\n"
"\n"
"/* Efeito ao passar o mouse nos t\u00edtulos das colunas */\n"
"QHeaderView::section:hover {\n"
"    background-color: #282c34;\n"
"    color: #ffffff;\n"
"}\n"
"\n"
"/* --- BARRAS DE ROLAGEM (ScrollBars) DA TABELA --- */\n"
"/* Barra Vertical */\n"
"QScrollBar:vertical {\n"
"    bac"
                        "kground-color: #1e222b;\n"
"    width: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background-color: #3f4451;          /* O \"trilho\" que se move */\n"
"    min-height: 20px;\n"
"    border-radius: 3px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background-color: #4b5263;          /* Destaque no scroll */\n"
"}\n"
"\n"
"/* Remove os bot\u00f5es de seta superior/inferior para um visual mais minimalista */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    background: none;\n"
"    height: 0px;\n"
"}\n"
"\n"
"/* Barra Horizontal */\n"
"QScrollBar:horizontal {\n"
"    background-color: #1e222b;\n"
"    height: 12px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background-color: #3f4451;\n"
"    min-width: 20px;\n"
"    border-radius: 3px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    background: none;\n"
"    width: 0px;\n"
""
                        "}\n"
"\n"
"/* Canto inferior direito onde as duas barras se encontram */\n"
"QAbstractScrollArea::corner {\n"
"    background-color: #1e222b;\n"
"}")
        self.lbl_img = QLabel(self.page_2)
        self.lbl_img.setObjectName(u"lbl_img")
        self.lbl_img.setGeometry(QRect(24, 445, 571, 311))
        self.label_3 = QLabel(self.page_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(24, 420, 421, 20))
        self.lbl_img_prd = QLabel(self.page_2)
        self.lbl_img_prd.setObjectName(u"lbl_img_prd")
        self.lbl_img_prd.setGeometry(QRect(470, 420, 130, 20))
        self.groupBox = QGroupBox(self.page_2)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(649, 429, 551, 341))
        self.groupBox.setStyleSheet(u"/* --- CONFIGURA\u00c7\u00c3O DO QGROUPBOX --- */\n"
"QGroupBox {\n"
"    background-color: #21252b;          /* Fundo ligeiramente mais claro que o fundo geral para dar relevo */\n"
"    border: 1px solid #2d3139;          /* Borda sutil contornando o bloco */\n"
"    border-radius: 6px;                 /* Cantos levemente arredondados */\n"
"    margin-top: 12px;                   /* D\u00e1 espa\u00e7o no topo para o t\u00edtulo n\u00e3o cortar */\n"
"    padding: 10px;                      /* Margem interna para os elementos n\u00e3o colarem na borda */\n"
"}\n"
"\n"
"/* Estiliza\u00e7\u00e3o do T\u00edtulo do GroupBox (ex: \"Estoque NOMUS\") */\n"
"QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    subcontrol-position: top left;      /* Alinha o t\u00edtulo no topo esquerdo */\n"
"    left: 10px;                         /* Afasta o texto um pouco da borda esquerda */\n"
"    padding: 0px 5px;                   /* Margem nas laterais do texto */\n"
"    color: #abb2bf;                     /* Cin"
                        "za claro t\u00e9cnico, id\u00eantico aos outros labels */\n"
"    font-size: 12px;\n"
"    font-weight: bold;                  /* Destaca que \u00e9 o t\u00edtulo da se\u00e7\u00e3o */\n"
"}")
        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.stackedWidget.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.tableSell = QTableWidget(self.page_4)
        self.tableSell.setObjectName(u"tableSell")
        self.tableSell.setGeometry(QRect(70, 90, 811, 451))
        self.linePrdSell = QLineEdit(self.page_4)
        self.linePrdSell.setObjectName(u"linePrdSell")
        self.linePrdSell.setGeometry(QRect(70, 50, 111, 31))
        self.label_4 = QLabel(self.page_4)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(70, 13, 111, 31))
        self.label_4.setAlignment(Qt.AlignCenter)
        self.lineDesSell = QLineEdit(self.page_4)
        self.lineDesSell.setObjectName(u"lineDesSell")
        self.lineDesSell.setGeometry(QRect(210, 50, 151, 31))
        self.label_5 = QLabel(self.page_4)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(210, 10, 150, 31))
        self.label_5.setAlignment(Qt.AlignCenter)
        self.frmSell = QFrame(self.page_4)
        self.frmSell.setObjectName(u"frmSell")
        self.frmSell.setGeometry(QRect(909, 89, 271, 451))
        self.frmSell.setFrameShape(QFrame.StyledPanel)
        self.frmSell.setFrameShadow(QFrame.Raised)
        self.btnSellMinus = QPushButton(self.frmSell)
        self.btnSellMinus.setObjectName(u"btnSellMinus")
        self.btnSellMinus.setGeometry(QRect(48, 22, 51, 41))
        self.btnSellMinus.setStyleSheet(u"border-image: url(:/icons/figures/excluir.png);")
        self.btnSellPlus = QPushButton(self.frmSell)
        self.btnSellPlus.setObjectName(u"btnSellPlus")
        self.btnSellPlus.setGeometry(QRect(178, 22, 51, 41))
        self.btnSellPlus.setStyleSheet(u"border-image: url(:/icons/figures/adicionar.png);")
        self.btnAddSell = QPushButton(self.frmSell)
        self.btnAddSell.setObjectName(u"btnAddSell")
        self.btnAddSell.setGeometry(QRect(51, 363, 171, 31))
        self.lineQtdSell = QLineEdit(self.frmSell)
        self.lineQtdSell.setObjectName(u"lineQtdSell")
        self.lineQtdSell.setGeometry(QRect(109, 22, 60, 40))
        self.lineQtdSell.setStyleSheet(u"font: 14pt \"Segoe UI\";")
        self.verticalLayoutWidget = QWidget(self.frmSell)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(30, 120, 221, 231))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.verticalLayoutWidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_6)

        self.lblCodeSell = QLabel(self.verticalLayoutWidget)
        self.lblCodeSell.setObjectName(u"lblCodeSell")
        self.lblCodeSell.setStyleSheet(u"font: 18pt \"Segoe UI\";")
        self.lblCodeSell.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lblCodeSell)

        self.label_7 = QLabel(self.verticalLayoutWidget)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_7)

        self.lbl_custo_totalSell = QLabel(self.verticalLayoutWidget)
        self.lbl_custo_totalSell.setObjectName(u"lbl_custo_totalSell")
        self.lbl_custo_totalSell.setStyleSheet(u"font: 18pt \"Segoe UI\";")
        self.lbl_custo_totalSell.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lbl_custo_totalSell)

        self.btnDesenho = QPushButton(self.frmSell)
        self.btnDesenho.setObjectName(u"btnDesenho")
        self.btnDesenho.setGeometry(QRect(51, 413, 171, 31))
        self.btnDesenho.setStyleSheet(u"background-color: rgb(85, 108, 78);")
        self.btn_searchSell = QPushButton(self.page_4)
        self.btn_searchSell.setObjectName(u"btn_searchSell")
        self.btn_searchSell.setGeometry(QRect(709, 47, 171, 31))
        self.stackedWidget.addWidget(self.page_4)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.tableCarrinho = QTableWidget(self.page_5)
        self.tableCarrinho.setObjectName(u"tableCarrinho")
        self.tableCarrinho.setGeometry(QRect(90, 60, 800, 451))
        self.btnConSell = QPushButton(self.page_5)
        self.btnConSell.setObjectName(u"btnConSell")
        self.btnConSell.setGeometry(QRect(740, 540, 150, 41))
        self.lblRespCarr = QLabel(self.page_5)
        self.lblRespCarr.setObjectName(u"lblRespCarr")
        self.lblRespCarr.setGeometry(QRect(590, 516, 301, 20))
        self.btnExcCarr = QPushButton(self.page_5)
        self.btnExcCarr.setObjectName(u"btnExcCarr")
        self.btnExcCarr.setGeometry(QRect(579, 540, 151, 41))
        self.btnExcCarr.setStyleSheet(u"background-color: rgb(255, 80, 80);")
        self.stackedWidget.addWidget(self.page_5)
        self.frmLateral = QFrame(self.centralwidget)
        self.frmLateral.setObjectName(u"frmLateral")
        self.frmLateral.setGeometry(QRect(10, 9, 70, 781))
        self.frmLateral.setStyleSheet(u"/* --- BOT\u00d5ES LATERAIS COM \u00cdCONES --- */\n"
"/* Aplica-se aos bot\u00f5es da barra lateral (frmLateral) */\n"
"QPushButton {\n"
"    background-color: rgb(106, 108, 127);        /* Fundo combinando com o GroupBox */\n"
"    border: 1px solid #2d3139;        /* Borda sutil */\n"
"    border-radius: 6px;               /* Cantos levemente arredondados */\n"
"    padding: 4px;                     /* Garante espa\u00e7amento interno uniforme */\n"
"    min-width: 40px;                  /* For\u00e7a um tamanho quadrado padr\u00e3o */\n"
"    min-height: 40px;\n"
"}\n"
"\n"
"/* O SEGREDO DOS \u00cdCONES: Inverter a cor preta do PNG original para branco/cinza t\u00e9cnico */\n"
"QPushButton QIcon, QPushButton {\n"
"    qproperty-iconSize: 22px 22px;    /* Controla o tamanho do \u00edcone dentro do bot\u00e3o */\n"
"}\n"
"\n"
"/* Quando o mouse passa por cima do bot\u00e3o (Hover) */\n"
"QPushButton:hover {\n"
"    background-color: #2b303a;        /* Clarea o fundo suavemente */\n"
"    border: 2px solid #0"
                        "07acc;        /* Borda com o azul t\u00e9cnico de destaque */\n"
"}\n"
"\n"
"/* Quando o bot\u00e3o \u00e9 clicado */\n"
"QPushButton:pressed {\n"
"    background-color: #1a1d24;\n"
"    border: 1px solid #005999;\n"
"}\n"
"\n"
"/* --- BOT\u00c3O HOME (Destaque no Rodap\u00e9) --- */\n"
"/* Se o seu bot\u00e3o home tiver um objectName espec\u00edfico, como 'btnHome' */\n"
"QPushButton#btnHome {\n"
"    background-color: #1e222b;        /* Mant\u00e9m o fundo integrado com a barra */\n"
"    border: 1px solid #2d3139;\n"
"}\n"
"\n"
"QPushButton#btnHome:hover {\n"
"    background-color: #21252b;\n"
"    border: 1px solid #007acc;\n"
"}")
        self.frmLateral.setFrameShape(QFrame.StyledPanel)
        self.frmLateral.setFrameShadow(QFrame.Raised)
        self.btnAnaliseCusto = QPushButton(self.frmLateral)
        self.btnAnaliseCusto.setObjectName(u"btnAnaliseCusto")
        self.btnAnaliseCusto.setGeometry(QRect(0, 80, 63, 63))
        self.btnAnaliseCusto.setStyleSheet(u"border-image: url(:/icons/figures/dolar.png);")
        self.btnUltimasVendas = QPushButton(self.frmLateral)
        self.btnUltimasVendas.setObjectName(u"btnUltimasVendas")
        self.btnUltimasVendas.setGeometry(QRect(0, 150, 63, 63))
        self.btnUltimasVendas.setStyleSheet(u"border-image: url(:/icons/figures/vendendo.png);")
        self.btn_home = QPushButton(self.frmLateral)
        self.btn_home.setObjectName(u"btn_home")
        self.btn_home.setGeometry(QRect(0, 700, 63, 63))
        self.btn_home.setStyleSheet(u"border-image: url(:/icons/figures/casa.png);")
        self.btnProdutos = QPushButton(self.frmLateral)
        self.btnProdutos.setObjectName(u"btnProdutos")
        self.btnProdutos.setGeometry(QRect(0, 10, 63, 63))
        self.btnProdutos.setStyleSheet(u"border-image: url(:/icons/figures/caixas.png);")
        self.btnEstoqueAssis = QPushButton(self.frmLateral)
        self.btnEstoqueAssis.setObjectName(u"btnEstoqueAssis")
        self.btnEstoqueAssis.setGeometry(QRect(0, 220, 63, 63))
        self.btnEstoqueAssis.setStyleSheet(u"border-image: url(:/icons/figures/caixa-aberta.png);")
        self.btnCarrinho = QPushButton(self.frmLateral)
        self.btnCarrinho.setObjectName(u"btnCarrinho")
        self.btnCarrinho.setGeometry(QRect(0, 290, 63, 63))
        self.btnCarrinho.setStyleSheet(u"border-image: url(:/icons/figures/vista-lateral-vazia-do-carrinho-de-compras.png);")
        MainWindow.setCentralWidget(self.centralwidget)
        self.frmLateral.raise_()
        self.stackedWidget.raise_()
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1292, 22))
        self.menuProjeto = QMenu(self.menubar)
        self.menuProjeto.setObjectName(u"menuProjeto")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuProjeto.menuAction())

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(4)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnBuscar.setText(QCoreApplication.translate("MainWindow", u"BUSCAR", None))
        self.btnCad.setText(QCoreApplication.translate("MainWindow", u"CADASTRAR ITENS", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"ESCOLHA A M\u00c1QUINA", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Aplicativo para a assist\u00eancia t\u00e9cnica. O objetivo inicial \u00e9 armazenar todas as destina\u00e7\u00f5es das pe\u00e7as que foram vendidas, para saber que modelo de pe\u00e7as existe em determinada m\u00e1quina", None))
        self.lbl_img.setText(QCoreApplication.translate("MainWindow", u"IMG PE\u00c7A", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"DESENHO DA VERS\u00c3O", None))
        self.lbl_img_prd.setText("")
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Estoque NOMUS", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"PRODUTO", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"DESCRI\u00c7\u00c3O", None))
        self.btnSellMinus.setText("")
        self.btnSellPlus.setText("")
        self.btnAddSell.setText(QCoreApplication.translate("MainWindow", u"ADICIONAR VENDA", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"C\u00f3digo do produto", None))
        self.lblCodeSell.setText(QCoreApplication.translate("MainWindow", u"%s", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Custo total", None))
        self.lbl_custo_totalSell.setText(QCoreApplication.translate("MainWindow", u"%s", None))
        self.btnDesenho.setText(QCoreApplication.translate("MainWindow", u"DESENHO", None))
        self.btn_searchSell.setText(QCoreApplication.translate("MainWindow", u"PESQUISAR", None))
        self.btnConSell.setText(QCoreApplication.translate("MainWindow", u"CONFIRMAR VENDA", None))
        self.lblRespCarr.setText("")
        self.btnExcCarr.setText(QCoreApplication.translate("MainWindow", u"Remover produto", None))
        self.btnAnaliseCusto.setText("")
        self.btnUltimasVendas.setText("")
        self.btn_home.setText("")
        self.btnProdutos.setText("")
        self.btnEstoqueAssis.setText("")
        self.btnCarrinho.setText("")
        self.menuProjeto.setTitle(QCoreApplication.translate("MainWindow", u"Projeto", None))
    # retranslateUi

