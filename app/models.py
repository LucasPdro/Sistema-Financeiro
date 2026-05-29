from . import db
from datetime import datetime

class Transacao(db.Model):
    __tablename__ = 'transacoes'
    
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(100), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    tipo = db.Column(db.String(10), nullable=False)  # 'entrada' ou 'saida'
    categoria = db.Column(db.String(50))
    data = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Transacao {self.descricao}>'