import socket
from comum import *

def escolherDado(opcaoEscolhida):
    if(opcaoEscolhida == 1):
        return 'id'
    elif(opcaoEscolhida == 2):
        return 'nome'
    elif(opcaoEscolhida == 3):
        return 'sabor'
    elif(opcaoEscolhida == 4):
        return 'fabricante'

    
def validar_resposta(prompt, tipo = str, condicao = lambda x: True, errorMessage = '\nErro de digitação\n'):
    while True:
        try:
            valor = tipo(input(prompt).replace(',', '.'))
            if condicao(valor):
                return valor
            else:
                print(errorMessage)
        except ValueError: 
            print(errorMessage)

sock_dados = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock_dados.connect(('127.0.0.1',50000))

print("\n-----------Bem vindo ao nosso sistema de gerenciamento de picolés-----------\n")

opcao_selecionada = None

while True:

    print("\nEscolha uma ação:")
    print('\t1 - Inserir\n\t2 - Buscar\n\t3 - Deletar\n\t4 - Modificar\n\t5 - Listas todos\n\t6 - Sair')

    opcao_selecionada = validar_resposta("\nO que deseja fazer: ", int, condicao = lambda x: (x >= 1 and x <=6))

    match opcao_selecionada:

        case 1:
            mensagem = 'a'.encode("utf-8")

            nome = validar_resposta('Nome do Picolé: ')
            sabor = validar_resposta('Sabor do Picolé: ')
            preco = int(validar_resposta('Preço: R$ ', float, condicao = lambda x: x >= 0)*100)
            fabricante = validar_resposta('Fabricante: ')
            quantidade = validar_resposta('Quantidade: ', int, condicao = lambda x: x >= 0)
            
            mensagem += montar_resposta_socket(nome, 2)
            mensagem += montar_resposta_socket(sabor, 2)
            mensagem += preco.to_bytes(2, 'big')
            mensagem += montar_resposta_socket(fabricante, 2)
            mensagem += quantidade.to_bytes(3, 'big')

            sock_dados.send(mensagem)

            id = int.from_bytes(sock_dados.recv(3),'big',signed=True)
            if (id >= 0):
                print('\nDado inserido com id ', id)
            else:
                print('\nDado não foi inserido')

        case 2:
            mensagem = 'b'.encode("utf-8")

            print('\nQual informação deseja buscar: ')
            print("\t1 - ID do picolé\n\t2 - Nome do picolé\n\t3 - Sabor do picolé\n\t4 - Fabricante do Picolé\n") 

            escolha = validar_resposta("Opção escolhida: ", int, condicao= lambda x: (x>=1 and x<=4))
            selecao = escolherDado(escolha)

            info_modificar = input(f'Buscar {selecao}: ')

            mensagem += montar_resposta_socket(selecao, 1)
            mensagem += montar_resposta_socket(info_modificar, 2)

            sock_dados.send(mensagem)

            quantidade_dados_retornada = int.from_bytes(sock_dados.recv(3), 'big')

            if quantidade_dados_retornada:
                for i in range(quantidade_dados_retornada):
                    id = int.from_bytes(sock_dados.recv(2), 'big', signed=True)
                    nome = receber_str_socket(sock_dados, 2)
                    sabor = receber_str_socket(sock_dados, 2)
                    preco = int.from_bytes(sock_dados.recv(2), 'big')
                    fabricante = receber_str_socket(sock_dados, 2)
                    quantidade = int.from_bytes(sock_dados.recv(3), 'big')

                    print(f'ID: {id} | Nome: {nome} | Sabor: {sabor} | Preço: {float(preco)/100} | Fabricante: {fabricante} | Quantidade: {quantidade}')
            else:
                print(f'Nenhum dado referente a {selecao}')
            
        case 3:
            mensagem = 'c'.encode("utf-8")

            print('\nQual informação deseja deletar: ')
            print("\t1 - ID do picolé\n\t2 - Nome do picolé\n\t3 - Sabor do picolé\n\t4 - Fabricante do Picolé\n")

            escolha = validar_resposta('Opção escolhida: ', int, condicao= lambda x: (x>=1 and x<=4))
            selecao = escolherDado(escolha)

            info_deletar = input(f'\nDeletar {selecao}: ')

            mensagem += montar_resposta_socket(selecao, 1)
            mensagem += montar_resposta_socket(info_deletar, 2)

            sock_dados.send(mensagem)
 
            quantidade_dados_deletados = int.from_bytes(sock_dados.recv(2), 'big')
            
            if quantidade_dados_deletados > 0:
                print(f'\nDeletados {quantidade_dados_deletados} dados -> {selecao}: {info_deletar}')
            else:
                print(f'\n{selecao}: {info_deletar} não encontrado')

        case 4:
            mensagem = 'd'.encode('utf-8')

            id_modificacao = validar_resposta("\nDigite o ID que deseja modificar: ", int, condicao= lambda x: (x>=1 and x<=6))

            print("\n\tOpções de modificação:")
            print("\t1 - Nome do produto\n\t2 - Sabor\n\t3 - Preço\n\t4 - Fabricante\n\t5 - Quantidade")

            decisao = validar_resposta('Modificar p/: ', int, condicao= lambda x: (x >= 1 and x <= 5))
            item_modificar = ''
            valor = -1
            modificacao = ''

            match decisao:
                case 1:
                    item_modificar = 'nome'
                    modificacao = input('Trocar nome p/: ')
                    
                case 2:
                    item_modificar = 'sabor'
                    modificacao = input('Trocar sabor p/: ')

                case 3:
                    item_modificar = 'preco'
                    valorFloat = float(input('Trocar preço p/: R$ ').replace(',', '.'))*100
                    valor = int(valorFloat)
                    modificacao = str(valor)

                case 4:
                    item_modificar = 'fabricante'
                    modificacao = input('Trocar fabricante p/: ') 

                case 5:
                    item_modificar = 'quantidade'
                    valor = int(input('Trocar quantidade p/: '))
                    modificacao = str(valor)

            mensagem += id_modificacao.to_bytes(2, 'big')         
            mensagem += montar_resposta_socket(item_modificar, 1)
            mensagem += montar_resposta_socket(modificacao, 2)

            sock_dados.send(mensagem)
            
            resposta = int.from_bytes(sock_dados.recv(1), 'big')

            if resposta:
                print(f"\nO id {id_modificacao} modificou o {item_modificar} com sucesso")
            else:
                print("\nProduto não encontrado")

            

        case 5:
            mensagem = 'e'.encode("utf-8")

            sock_dados.send(mensagem)

            quantidade_dados_retornada = int.from_bytes(sock_dados.recv(3), 'big')

            if quantidade_dados_retornada:
                for i in range(quantidade_dados_retornada):
                    id = int.from_bytes(sock_dados.recv(2), 'big', signed=True)
                    nome = receber_str_socket(sock_dados, 2)
                    sabor = receber_str_socket(sock_dados, 2)
                    preco = int.from_bytes(sock_dados.recv(2), 'big')
                    fabricante = receber_str_socket(sock_dados, 2)
                    quantidade = int.from_bytes(sock_dados.recv(3), 'big')

                    print(f'ID: {id} | Nome: {nome} | Sabor: {sabor} | Preço: R$ {float(preco)/100} | Fabricante: {fabricante} | Quantidade: {quantidade}')

            else:
                print('Banco de dados vazio')

        case 6:
            print('\nEncerrando conexão')
            sock_dados.send('f'.encode('utf-8'))
            sock_dados.close()
            break

