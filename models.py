#models.py
#modulo de definição dos modelos de dados (ORM) da aplicação
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
bcrypt = Bcrypt()


#modelo de dados para um aadministrador
#representa a tabela 'admin' no banco de dados
class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cpf = db.Column(db.String(11), unique=True, nullable=False)
    nome = db.Column(db.String(100), nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    perfil = db.Column(db.String(20), default='administrador', nullable=False)

    #construtor para a classe admin
    def __init__(self, cpf, nome, senha):
        self.cpf = cpf
        self.nome = nome
        #gera o hash da senha fornecida usando bcrypt e o armazena
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')

    #verifica se a senha fornecida corresponde ao hash armazenado
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)

#modelo de dados para um paciente
class Paciente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cpf = db.Column(db.String(11), unique=True, nullable=False)
    nome_completo = db.Column(db.String(150), nullable=False)
    data_nascimento = db.Column(db.String(10), nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    dados_clinicos_iniciais = db.Column(db.Text, nullable=True)  # Campo opcional
    perfil = db.Column(db.String(20), default='paciente', nullable=False)

    def __init__(self, cpf, nome_completo, data_nascimento, senha, dados_clinicos_iniciais=""):
        #construtor para a classe paciente
        self.cpf = cpf
        self.nome_completo = nome_completo
        self.data_nascimento = data_nascimento
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
        self.dados_clinicos_iniciais = dados_clinicos_iniciais

    def verificar_senha(self, senha): #verifica se a senha fornecida corresponde ao hash armazenado
        return bcrypt.check_password_hash(self.senha_hash, senha)

    def to_dict(self):
        return {
            "id": self.id,
            "cpf": self.cpf,
            "nome_completo": self.nome_completo,
            "data_nascimento": self.data_nascimento,
            "dados_clinicos_iniciais": self.dados_clinicos_iniciais
        }

#modelo de dados para um profissional de saude
class Profissional(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cpf = db.Column(db.String(11), unique=True, nullable=False)
    nome_completo = db.Column(db.String(150), nullable=False)
    especialidade = db.Column(db.String(100), nullable=False)
    registro_conselho = db.Column(db.String(50), nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    perfil = db.Column(db.String(20), default='profissional', nullable=False)

    def __init__(self, cpf, nome_completo, especialidade, registro_conselho, senha):
        #Construtor para a classe Profissional.
        self.cpf = cpf
        self.nome_completo = nome_completo
        self.especialidade = especialidade
        self.registro_conselho = registro_conselho
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')

    #verifica se a senha fornecida corresponde ao hash armazenado
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)