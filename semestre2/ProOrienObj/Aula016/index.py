#comando para rodar o banco de dados na mesma pasta em que esta caso tu faça na pasta faculdade e nao na da aula 16
#cd semestre2/ProOrienObj/Aula016
#python index.py

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import IntegrityError

DATABASE_URL = "sqlite:///labmarker.db"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

class Inventario(Base):
    __tablename__ = 'inventario'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    equipamentos = Column(String(100), nullable=False, unique=True)
    quantidades = Column(Integer, nullable=False)
    valores = Column(Float, nullable=False)


def Cadastrar(equipamentos,quantidades,valores):
    Novo_Item = Inventario(
        equipamentos = equipamentos,
        quantidades = quantidades,
        valores = valores
    )
    try:
        session.add(Novo_Item)
        session.commit()
        print(f'Produto {equipamentos} adicionado com sucesso!')
    except IntegrityError:
        session.rollback()
        print(f'O equipamento "{equipamentos}" já está cadastrado.')


def Listar():
    Tabela_Itens = session.query(Inventario).all()

    if Tabela_Itens:
        for Itens in Tabela_Itens:
            print(
                f'ID: {Itens.id} | '
                f'Descrição: {Itens.equipamentos} | '
                f'Quantidade: {Itens.quantidades} | '
                f'Valor: R$ {Itens.valores:.2f}'
            )
    else:
        print('Nenhum Item encontrado.')

def Emprestar(equipamentos):
    equipamento = session.query(Inventario).filter_by(equipamentos = equipamentos).first()

    if equipamento:
        while True:
            try:
                emprestar = int(input('quantidade que deseja emprestar: '))
                break
            except:
                print('digite algo valido.')
        if emprestar >  0:
            if emprestar <= equipamento.quantidades:
                equipamento.quantidades = equipamento.quantidades - emprestar
                print('Produto atualizado com sucesso.')
            else:
                print('Quantidade inválida. Valor anterior mantido.')
        else:
            print('valor 0 digitado devido isso nenhuma quantidade sera emprestada')
        session.commit()
    else:
        print(f'equipamento {equipamentos} não encontrado.')

def Devolver(equipamentos):
    equipamento = session.query(Inventario).filter_by(equipamentos = equipamentos).first()

    if equipamento:
        while True:
            try:
                devolver = int(input('quantidade que deseja devolver: '))
                break
            except:
                print('digite algo valido.')
        if devolver >  0:
            if devolver <= equipamento.quantidades:
                equipamento.quantidades = equipamento.quantidades + emprestar
                print('Produto atualizado com sucesso.')
            else:
                print('Quantidade inválida. Valor anterior mantido.')
        else:
            print('valor 0 digitado devido isso nenhuma quantidade sera devolvida')
        session.commit()
    else:
        print(f'equipamento {equipamentos} não encontrado.')

def Excluir(equipamentos):
    equipamento = session.query(Inventario).filter_by(equipamentos = equipamentos).first()

    if equipamento:
        while True:
            resposta = input(f'tem certeza que deseja excluir {equipamentos} Sim - S / Não - N: ').strip().title()
            if resposta == "Sim" or resposta == "S":
                session.delete(equipamento)
                session.commit()
                print(f'equipamento {equipamentos} deletado com sucesso.')
            else:
                print('se mudar de ideia volte aqui')
    
    else:
        print(f'equipamento {equipamentos} não encontrado.')

def Menu():
    while True:
        for i in range(60):
            print('-',end='')
        print('\n********LabMarker*********')
        for i in range(60):
            print('-',end='')
        print(
            '\n1 - Cadastrar novo item'
            '\n2 - Listar Itens'
            '\n3 - Emprestar Itens'
            '\n4 - Devolver Itens'
            '\n5 - Excluir Itens'
            '\nFIM - Sair')
        try:
            escolha = input('Escolha uma das opções validas: ')
            if escolha.upper() == "FIM":
                print("obrigado por usar nosso sistema")
                break
            else:
                escolha = int(escolha)
        except:
            print('voce escolheu uma opção invalida')
        if escolha == 1:
            equipamentos = input('Equipamento que deseja adicionar: ').strip().title()
            while True:
                try:
                    quantidades = int(input('quantidade do equipamento: '))
                    valores = float(input('valor do equipamento: R$').replace(',', '.'))
                    break
                except:
                    print('algo invalido fo digitado')
            Cadastrar(equipamentos,quantidades,valores)
        elif escolha == 2:
            Listar()
        elif escolha == 3:
            Listar()
            equipamentos = input('Equipamento que deseja emprestar: ').strip().title()
            Emprestar(equipamentos)
        elif escolha == 4:
            Listar()
            equipamentos = input('Equipamento que deseja devolver: ').strip().title()
            Devolver(equipamentos)
        elif escolha == 5:
            Listar()
            equipamentos = input('Equipamento que deseja excluir: ').strip().title()
            Excluir(equipamentos)
        else:
            print('escolha uma opção valida')

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    Menu()