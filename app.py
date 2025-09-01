#app.py
#modulo principal da aplicação flask
import os
from flask import Flask
from flask_jwt_extended import JWTManager
from models import db, bcrypt
from routes import api_bp

#cria uma instancia da aplicação flaski
def create_app():
    app = Flask(__name__)

    #configurações da aplicação

    #define um diretório base do projeto para caminhos seguros
    base_dir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(base_dir, 'instance', 'hospital.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = 'uma-chave-secreta-muito-forte'

    #inicialização de extensões

    #associa a instância do SQLAlchemy e aplicação Flask
    db.init_app(app)
    #associa a instância do Bcrypt (para hashing de senhas)
    bcrypt.init_app(app)
    #inicializa o gerenciador de JWT, associando-o a aplicação
    jwt = JWTManager(app)

    #registro de blueprints
    app.register_blueprint(api_bp, url_prefix='/api')

    #criação do banco de dados
    with app.app_context():

        if not os.path.exists(os.path.join(base_dir, 'instance')):
            os.makedirs(os.path.join(base_dir, 'instance'))

        db.create_all()

    return app


#bloco de execução principal
if __name__ == '__main__':
    #cria a aplicação usando a factory function
    app = create_app()
    #inicia o servidor de desenvolvimento do flask
    app.run(debug=True)