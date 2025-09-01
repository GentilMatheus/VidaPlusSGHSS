#routes.py

#modulo de definição das rotas (endpoints) da API

from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, Paciente
from auth import validar_cpf, perfil_necessario, autenticar_usuario

#cria um objeto blueprint, ele funciona como uma mini-aplicação flask
api_bp = Blueprint('api', __name__)


@api_bp.route('/login', methods=['POST'])
def login():
    #endpoint para autenticação de usuarios
    dados = request.get_json()
    cpf = dados.get('cpf')
    senha = dados.get('senha')
    perfil = dados.get('perfil')

    #validação para garantir que os campos necessarios foram enviados
    if not all([cpf, senha, perfil]):
        return jsonify({"msg": "CPF, senha e perfil são obrigatórios"}), 400

    #valida o formato do CPF
    cpf_padrao = validar_cpf(cpf)
    if not cpf_sanitizado:
        return jsonify({"msg": "Formato de CPF inválido"}), 400

    #função para autenticar o usuario
    usuario = autenticar_usuario(cpf_padrao, senha, perfil)

    if not usuario:
        return jsonify({"msg": "Credenciais inválidas"}), 401

    #define o CPF do usuario como a identidade principal de token
    identidade_principal = usuario.cpf

    claims_adicionais = {
        "perfil": usuario.perfil,
        "nome": getattr(usuario, 'nome', getattr(usuario, 'nome_completo', ''))
    }

    #criar token de acesso JWT, identidade e claims
    token_de_acesso = create_access_token(identity=identidade_principal, additional_claims=claims_adicionais)

    return jsonify(access_token=token_de_acesso)


#metodos para o admin
@api_bp.route('/admin/pacientes', methods=['POST'])
@perfil_necessario('administrador')
def cadastrar_paciente():

    #endpoint para cadastrar novo paciente
    dados = request.get_json()
    cpf = dados.get('cpf')
    nome_completo = dados.get('nome_completo')
    data_nascimento = dados.get('data_nascimento')
    senha = dados.get('senha')

    if not all([cpf, nome_completo, data_nascimento, senha]):
        return jsonify({"msg": "Todos os campos são obrigatórios"}), 400

    cpf_padrao = validar_cpf(cpf)
    if not cpf_padrao:
        return jsonify({"msg": "Formato de CPF inválido"}), 400

    #comando para verificar se ja existe um paciente com o mesmo CPF
    if Paciente.query.filter_by(cpf=cpf_padrao).first():
        return jsonify({"msg": "CPF já cadastrado"}), 409

    #cria uma nova instância do modelo Paciente
    novo_paciente = Paciente(
        cpf=cpf_padrao,
        nome_completo=nome_completo,
        data_nascimento=data_nascimento,
        senha=senha,
        dados_clinicos_iniciais=dados.get('dados_clinicos_iniciais', '')
    )
    #adiciona o novo paciente ao banco de dados
    db.session.add(novo_paciente)
    db.session.commit()
    return jsonify({"msg": "Paciente cadastrado com sucesso", "paciente": novo_paciente.to_dict()}), 201


@api_bp.route('/admin/pacientes', methods=['GET'])
@perfil_necessario('administrador')
def listar_pacientes():

    #endpoint para listar todos os pacientes cadastrados
    lista_pacientes = Paciente.query.all()
    return jsonify([paciente.to_dict() for paciente in lista_pacientes]), 200


#metodos para paciente
@api_bp.route('/paciente/meu_perfil', methods=['GET'])
@perfil_necessario('paciente')
def ver_meu_perfil():

    #endpoint para o paciente logado visualizar seus proprios dados
    cpf_logado = get_jwt_identity()
    paciente = Paciente.query.filter_by(cpf=cpf_logado).first_or_404()

    return jsonify(paciente.to_dict()), 200