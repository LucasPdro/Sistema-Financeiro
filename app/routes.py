from flask import Blueprint, render_template, request, redirect, url_for
from .models import Transacao
from . import db

# Criamos um Blueprint chamado 'main'
main = Blueprint('main', __name__)

@main.route('/')
def index():
    transacoes = Transacao.query.order_by(Transacao.data.desc()).all()
    total_entradas = sum(t.valor for t in transacoes if t.tipo == 'entrada')
    total_saidas = sum(t.valor for t in transacoes if t.tipo == 'saida')
    return render_template('index.html', transacoes=transacoes, total_entradas=total_entradas, total_saidas=total_saidas)

@main.route('/transacoes')
def transacoes_page():
    return render_template('transacoes.html')

@main.route('/salvar_transacao', methods=['POST'])
def salvar_transacao():
    nova = Transacao(
        descricao=request.form.get('descricao'),
        valor=float(request.form.get('valor')),
        tipo=request.form.get('tipo'),
        categoria=request.form.get('categoria')
    )
    db.session.add(nova)
    db.session.commit()
    return redirect(url_for('main.index'))