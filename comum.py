def montar_resposta_socket(text, tamBytes):
    return len(text.encode("utf-8")).to_bytes(tamBytes,'big') + text.encode("utf-8")

def receber_str_socket(sock, tamBytes):
    tam = int.from_bytes(sock.recv(tamBytes), 'big')
    
    return sock.recv(tam).decode('utf-8')