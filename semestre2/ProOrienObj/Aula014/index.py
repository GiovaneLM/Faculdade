
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///produto.db"

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()


class Produto(Base):
    __tablename__ = 'produto'

    id = Column(Integer, primary_key=True, autoincrement=True)
    descricao = Column(String(100), nullable=False)
    quantidade = Column(Integer, nullable=False)
    valor = Column(Float, nullable=False)


# ADICIONAR PRODUTO
def insert_Produto(descricao, quantidade, valor):
    new_Produto = Produto(
        descricao=descricao,
        quantidade=quantidade,
        valor=valor
    )

    session.add(new_Produto)
    session.commit()

    print(f'Produto {descricao} adicionado com sucesso!')


# LISTAR PRODUTOS
def list_Produtos():
    all_Produtos = session.query(Produto).all()

    if all_Produtos:
        for produto in all_Produtos:
            print(
                f'ID: {produto.id} | '
                f'Descrição: {produto.descricao} | '
                f'Quantidade: {produto.quantidade} | '
                f'Valor: R$ {produto.valor:.2f}'
            )
    else:
        print('Nenhum produto encontrado.')


# ATUALIZAR PRODUTO PELA DESCRIÇÃO
def update_Produto(descricao):
    produto = session.query(Produto).filter_by(
        descricao=descricao
    ).first()

    if produto:
        new_descricao = input('Nova descrição: ')
        new_quantidade = input('Nova quantidade: ')
        new_valor = input('Novo valor: ')

        if new_descricao.strip():
            produto.descricao = new_descricao

        if new_quantidade.strip():
            try:
                produto.quantidade = int(new_quantidade)
            except ValueError:
                print('Quantidade inválida. Valor anterior mantido.')

        if new_valor.strip():
            try:
                produto.valor = float(new_valor.replace(',', '.'))
            except ValueError:
                print('Valor inválido. Valor anterior mantido.')

        session.commit()
        print('Produto atualizado com sucesso.')

    else:
        print(f'Produto {descricao} não encontrado.')


# ATUALIZAR PRODUTO PELO ID
def update_Produto_id(id):
    produto = session.query(Produto).filter_by(id=id).first()

    if produto:
        new_descricao = input('Nova descrição: ')
        new_quantidade = input('Nova quantidade: ')
        new_valor = input('Novo valor: ')

        if new_descricao.strip():
            produto.descricao = new_descricao

        if new_quantidade.strip():
            try:
                produto.quantidade = int(new_quantidade)
            except ValueError:
                print('Quantidade inválida. Valor anterior mantido.')

        if new_valor.strip():
            try:
                produto.valor = float(new_valor.replace(',', '.'))
            except ValueError:
                print('Valor inválido. Valor anterior mantido.')

        session.commit()
        print(f'Produto ID {id} atualizado com sucesso.')

    else:
        print(f'Produto ID {id} não encontrado.')


# DELETAR PRODUTO PELA DESCRIÇÃO
def delete_Produto(descricao):
    produto = session.query(Produto).filter_by(
        descricao=descricao
    ).first()

    if produto:
        session.delete(produto)
        session.commit()
        print(f'Produto {descricao} deletado com sucesso.')

    else:
        print(f'Produto {descricao} não encontrado.')


# DELETAR PRODUTO PELO ID
def delete_Produto_id(id):
    produto = session.query(Produto).filter_by(id=id).first()

    if produto:
        descricao = produto.descricao

        session.delete(produto)
        session.commit()

        print(f'Produto ID {id} ({descricao}) deletado com sucesso.')

    else:
        print(f'Produto ID {id} não encontrado.')


# MENU PRINCIPAL
def main():
    while True:
        print('\n===== CONTROLE DE PRODUTOS =====')
        print('1. Adicionar produto')
        print('2. Atualizar produto pela descrição')
        print('3. Deletar produto pela descrição')
        print('4. Listar produtos')
        print('5. Atualizar produto por ID')
        print('6. Deletar produto por ID')
        print('7. Sair')

        choice = input('Opção: ')

        if choice == '1':
            descricao = input('Descrição do produto: ')

            while True:
                try:
                    quantidade = int(input('Quantidade: '))
                    break
                except ValueError:
                    print('Digite uma quantidade em números inteiros.')

            while True:
                try:
                    valor = float(
                        input('Valor: R$ ').replace(',', '.')
                    )
                    break
                except ValueError:
                    print('Digite um valor numérico válido.')

            insert_Produto(descricao, quantidade, valor)

        elif choice == '2':
            list_Produtos()
            descricao = input('Descrição do produto: ')
            update_Produto(descricao)

        elif choice == '3':
            list_Produtos()
            descricao = input('Descrição do produto: ')
            delete_Produto(descricao)

        elif choice == '4':
            list_Produtos()
            input('[Enter] Continua!')

        elif choice == '5':
            list_Produtos()

            try:
                id = int(input('ID do produto para atualizar: '))
                update_Produto_id(id)
            except ValueError:
                print('Digite um ID válido.')

        elif choice == '6':
            list_Produtos()

            try:
                id = int(input('ID do produto para deletar: '))
                delete_Produto_id(id)
            except ValueError:
                print('Digite um ID válido.')

        elif choice == '7':
            print('Saindo...')
            break

        else:
            print('Opção inválida. Tente novamente.')


if __name__ == "__main__":
    Base.metadata.create_all(engine)

    try:
        main()
    finally:
        session.close()
