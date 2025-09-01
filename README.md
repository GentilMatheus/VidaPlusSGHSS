Funcionalidades
Autenticação Segura: Login e proteção de rotas utilizando JSON Web Tokens (JWT).
Controle de Acesso por Perfil (RBAC): Três níveis de acesso distintos:

        administrador: Gerenciamento total de usuários e dados do sistema.

        paciente: Acesso apenas aos seus próprios dados.

        profissional: (Estrutura pronta para futuras implementações, como gerenciamento de prontuários).

Gerenciamento de Pacientes: Endpoints para administradores cadastrarem e listarem pacientes.
Persistência de Dados: Uso do SQLAlchemy ORM com um banco de dados SQLite.
Segurança de Senhas: As senhas são armazenadas de forma segura utilizando hashing com Bcrypt.
Tecnologias Utilizadas

    Backend: Python 3

    Framework: Flask

    Autenticação: Flask-JWT-Extended

    Banco de Dados: SQLite

    ORM: Flask-SQLAlchemy

    Criptografia de Senhas: Flask-Bcrypt

Configuração do Ambiente Local
Siga os passos abaixo para executar o projeto na sua máquina.

Clone o Repositório Bash
git clone https://github.com/seu-usuario/nome-do-repositorio.git
cd nome-do-repositorio

Crie e Ative um Ambiente Virtual
Bash

python -m venv venv
venv\Scripts\activate

Instale as Dependências

Crie um arquivo chamado requirements.txt na raiz do projeto com o seguinte conteúdo:
Plaintext

Flask
Flask-SQLAlchemy
Flask-Bcrypt
Flask-JWT-Extended

Em seguida, instale as dependências com o pip:
Bash

pip install -r requirements.txt

Popule o Banco de Dados

O projeto inclui um script para limpar o banco de dados e criar usuários iniciais para teste (um administrador, um paciente e um profissional).
Bash

python seed.py

Você verá a mensagem "Banco de dados populado com sucesso!" no terminal.

Execute a Aplicação

Inicie o servidor de desenvolvimento do Flask:
Bash

python app.py

A API estará rodando em http://127.0.0.1:5000 e pronta para realizar testes no insomnia ou postman

