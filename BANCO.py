
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db  # Mudamos de 'firestore' para 'db'
import pyrebase
import sqlite3

class FIREBASE_SAIBOT:
    def __init__(self):
        # Variável para armazenar o token do usuário logado
        self.user_token = None 
        self.config_banco_dev()
        self.fazer_login('gabriel@mecalonia.com','hisen123')
        
    def config_banco_dev(self):
        firebaseConfig = {
            'apiKey': "AIzaSyDkLsZx7hivM-9OQRJUgPgOrTdbTyx5JY0",
            'authDomain': "saibot-dev-41cdb.firebaseapp.com",
            'databaseURL': "https://saibot-dev-41cdb-default-rtdb.firebaseio.com",
            'projectId': "saibot-dev-41cdb",
            'storageBucket': "saibot-dev-41cdb.appspot.com",
            'messagingSenderId': "273677117142",
            'appId': "1:273677117142:web:6cb0cae2d5cf61272acb77",
            'measurementId': "G-W9002P3SLB"
        }
        self.firebaseConfig = firebaseConfig
        self.firebase = pyrebase.initialize_app(self.firebaseConfig)
        
        # Inicializa os módulos necessários do Pyrebase
        self.auth = self.firebase.auth()  # ADICIONADO: Necessário para fazer login
        self.db = self.firebase.database()
        self.storage = self.firebase.storage()
        print("Conectado ao Firebase Saibot")

    def fazer_login(self, email, senha):
        """Autentica o operador do sistema e salva o token de acesso"""
        try:
            usuario = self.auth.sign_in_with_email_and_password(email, senha)
            # Salva o idToken gerado pelo Firebase para usar nas requisições do banco
            self.user_token = usuario['idToken']
            print(f"🔒 Usuário {email} autenticado com sucesso!")
            return True
        except Exception as e:
            print(f"❌ Erro de autenticação: {e}")
            self.user_token = None
            return False
    
    def get_allMaq(self):
        """Retorna uma lista apenas com os códigos/números de série das máquinas usando o token ativo"""
        try:
            # CORREÇÃO: Passa o token armazenado para validar a regra de segurança do banco
            maquinas_ref = self.db.child("controle_maquinas").child("maquinas").get(self.user_token)
            
            if maquinas_ref.val():
                lista_series = [maquina.key() for maquina in maquinas_ref.each()]
                return lista_series
            return []
            
        except Exception as e:
            print(f"❌ Erro ao buscar números de série: {e}")
            return []
    def get_allProd(self):
        produtos = self.db.child("produtos").get(self.user_token).val()
        return produtos
        

class FIREBASE_OMNIS:
    def __init__(self):
        self.key = 'omnis-dev-bd429-firebase-adminsdk-fbsvc-66319b6f27'
        cred = credentials.Certificate(f"{self.key}.json")

        # 2. Inicializar o app do Firebase no Python
        firebase_admin.initialize_app(cred, {
            'databaseURL': 'https://omnis-dev-bd429-default-rtdb.firebaseio.com/'
        })
        self.db_O = db.reference('VENDAS')

        print("🔥 Conexão com o Firebase estabelecida com sucesso!")
        self.maquinas = None

        try:
            # No Realtime Database trabalhamos com caminhos/referências (como pastas)
            self.maquinas = self.db_O.child('maquinas').child('serie')
            
            
        except Exception as e:
            print("error", e)
            
    def fn_addProd(self,serie,dados):
        self.db_O.child(serie).push(dados)
    
    def fn_getProd(self,serie):
        return self.db_O.child(serie).get()
        
    
class LOCAL:
    def __init__(self, nomeBanco):
        self.nomeBanco = nomeBanco
        self.conexao = sqlite3.connect(self.nomeBanco, check_same_thread=False)
        self.cursor = self.conexao.cursor()
        print(f"Conectado ao banco: {self.nomeBanco}")

 
    def getAll(self):
        self.cursor.execute("SELECT codigo_produto, descricao_produto, custo_medio_unitario, nome_setor, saldo_estoque FROM estoque")
        resultado = self.cursor.fetchall()
        return resultado
    

    def fechar(self):
        self.conexao.close()