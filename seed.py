#seed.py

#script para preencher o banco de dados com dados iniciais

from app import create_app
from models import db, Admin, Paciente, Profissional

#cria uma instância da aplicação
app = create_app()

with app.app_context():
    print("Limpando o banco de dados...")
    db.drop_all()
    db.create_all()

    print("Criando usuários iniciais...")

    #comando para criar o admin
    #verifica se admin com este CPF já existe para evitar duplicação
    if not Admin.query.filter_by(cpf='05023757013').first():
        admin = Admin(cpf='05023757013', nome='Matheus Gentil', senha='gentil')
        db.session.add(admin)

    #comando para criar paciente
    if not Paciente.query.filter_by(cpf='11122233344').first():
        paciente = Paciente(
            cpf='11122233344',
            nome_completo='Ana Paula',
            data_nascimento='2002-02-06',
            senha='ana',
            dados_clinicos_iniciais='Gestante'
        )
        db.session.add(paciente)

    #comando para criar profissional da saude
    if not Profissional.query.filter_by(cpf='55566677788').first():
        profissional = Profissional(
            cpf='55566677788',
            nome_completo='Dra. Francelli',
            especialidade='Cardiologia',
            registro_conselho='CRM-SP 12345',
            senha='fran'
        )
        db.session.add(profissional)

    #comando para confirmar as operações e salvar no banco de dados
    db.session.commit()
    print("Banco de dados preenchido com sucesso!")