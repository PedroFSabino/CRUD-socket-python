import socket
import database
from comum import *

database = database.Database()

conector = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
conector.bind(('127.0.0.1',50000))
conector.listen(2)
conector.settimeout(1.0)

while True: 
    try:
        sock_dados, _ = conector.accept()
        print('Cliente conectado')

        while True:
            try:
                opcode = sock_dados.recv(1)

                if not opcode:
                    print('Cliente Desconectado')
                    break
                
                opcode = opcode.decode("UTF-8")
        
                match(opcode):
                    # Inserção de produto no DB
                    case 'a':
                        nome = receber_str_socket(sock_dados, 2)
                        sabor = receber_str_socket(sock_dados, 2)
                        preco = int.from_bytes(sock_dados.recv(2), 'big')
                        fabricante = receber_str_socket(sock_dados, 2)
                        quantidade = int.from_bytes(sock_dados.recv(3), 'big')

                        id = database.adicionar(nome, sabor, preco, fabricante, quantidade)
                        if id is None:
                            id = -1
                        mensagem_retorno = id.to_bytes(3,'big',signed=True)
                        sock_dados.send(mensagem_retorno)

                    # Busca de produto no DB
                    case 'b':
                        pesquisaDB = receber_str_socket(sock_dados, 1)
                        info_buscada = receber_str_socket(sock_dados, 2)

                        resultadoPesquisaDB = database.buscar(pesquisaDB, info_buscada)

                        tamGeral = len(resultadoPesquisaDB)

                        mensagem = tamGeral.to_bytes(3, 'big')

                        if(resultadoPesquisaDB):
                            for item in resultadoPesquisaDB:
                                mensagem += int(item[0]).to_bytes(2, 'big')
                                mensagem += montar_resposta_socket(item[1], 2)
                                mensagem += montar_resposta_socket(item[2], 2)
                                mensagem += int(item[3]).to_bytes(2, 'big')
                                mensagem += montar_resposta_socket(item[4], 2)
                                mensagem += int(item[5]).to_bytes(3, 'big')

                        sock_dados.send(mensagem)

                    # Deletar produto no DB
                    case 'c':
                        tipoParaDeletar = receber_str_socket(sock_dados, 1)
                        infoParaDeletar = receber_str_socket(sock_dados, 2)

                        resultado_buscaDB = database.buscar(tipoParaDeletar, infoParaDeletar)

                        quantidade_arquivos_deletados = len(resultado_buscaDB)

                        if resultado_buscaDB:
                            database.deletar(tipoParaDeletar, infoParaDeletar)

                        resposta = quantidade_arquivos_deletados.to_bytes(2, 'big')
                        sock_dados.send(resposta)

                    # Modificação de dados no DB
                    case 'd':
                        id_modificacao = int.from_bytes(sock_dados.recv(2), 'big')
                        item_modificar = receber_str_socket(sock_dados, 1)
                        modificacao = receber_str_socket(sock_dados, 2)

                        registro = database.buscar('id', id_modificacao)
                        if registro:
                            database.Modificar_info(id_modificacao, item_modificar, modificacao)
                            mensagem = (1).to_bytes(1, 'big')
                        else:
                            mensagem = (0).to_bytes(1, 'big')

                        sock_dados.send(mensagem)

                    case 'e':
                        dados_recebidos = database.Mostrar_tudo()
                        
                        tam_lista = len(dados_recebidos)

                        mensagem = tam_lista.to_bytes(3, 'big')

                        if dados_recebidos:
                            for item in dados_recebidos:
                                mensagem += int(item[0]).to_bytes(2, 'big')
                                mensagem += montar_resposta_socket(item[1], 2)
                                mensagem += montar_resposta_socket(item[2], 2)
                                mensagem += int(item[3]).to_bytes(2, 'big')
                                mensagem += montar_resposta_socket(item[4], 2)
                                mensagem += int(item[5]).to_bytes(3, 'big')

                        sock_dados.send(mensagem)

                    case 'f':
                        print('Cliente desconectou')
                        break

                    case _:
                        print('Comando Desconhecido')
                        break

            except (ConnectionResetError, ConnectionAbortedError, OSError) as e:
                print(f"Conexão perdida com cliente: {e}")
                break
            except Exception as e:
                print(f"Erro ao processar requisição: {e}")
                break
    
        sock_dados.close()

    except socket.timeout:
        continue
    except KeyboardInterrupt:
        print("Servidor sendo encerrado...")
        break
    except Exception as e:
        print(f"Erro no servidor: {e}")

conector.close()
print("Servidor encerrado.")
