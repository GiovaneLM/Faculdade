from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "sqlite:///gachalive.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()


class Usuario(Base):
    __tablename__ = 'usuario'
    id_user = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(225),nullable=False)
    email = Column(String(225), nullable=False)
    senha = Column(String(225), nullable=False)
    pontos = Column(Integer, nullable=False)
    
def insert_Usuario(nome,email,senha,pontos):
    new_Usuario = Usuario(nome = nome, senha = senha, email = email,pontos = 0)
    session.add(new_Usuario)
    session.commit()
    print(f'Usuário {nome} adicionado com sucesso!')
    
def missao_completa(nome,ponto):
    usuario = session.query(Usuario).filter_by(nome=nome).first()
    if usuario:
        new_pontos = usuario.pontos + ponto