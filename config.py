import os

class Config:
    # Comente a linha antiga e adicione esta:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///fs_financeiro.db'
    
    # Mantenha o restante como está
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'uma-chave-qualquer'