#auth.py

#modulos para autenticação, autorização e validação
import re
from functools import wraps
from flask import jsonify, request
from flask_jwt_extended import verify_jwt_in_request, get_jwt
from models import Admin, Profissional, Paciente

def validar_cpf(cpf):

    #Limpa e valida uma string de CPF

    cpf_padrao = re.sub(r'\D', '', cpf)
    #verifica se o cpf tem 11 caracteres e se todos são digitos
    if len(cpf_padrao) == 11 and cpf_padrao.isdigit():
        return cpf_padrao
    return None

def perfil_necessario(perfil_requerido):

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            if claims.get('perfil') != perfil_requerido:
                return jsonify({"msg": "Acesso não autorizado para este perfil"}), 403 # Forbidden
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def autenticar_usuario(cpf, senha, perfil):

    #função centralizada para autenticação de usuarios
    usuario = None
    #seleciona o model correto com base no perfil de usuario
    if perfil == 'administrador':
        usuario = Admin.query.filter_by(cpf=cpf).first()
    elif perfil == 'profissional':
        usuario = Profissional.query.filter_by(cpf=cpf).first()
    elif perfil == 'paciente':
        usuario = Paciente.query.filter_by(cpf=cpf).first()

    #se o usuario foi encontrado e a senha corresponde ao hash, retorna o objeto do usuario
    if usuario and usuario.verificar_senha(senha):
        return usuario
    return None