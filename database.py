import sqlite3

class Database:

    def __init__(self):
        self.conexao = sqlite3.connect("Picoles.db")
        cursor = self.conexao.cursor()
        cursor.execute("""CREATE TABLE IF NOT EXISTS Picoles(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            sabor TEXT NOT NULL,
            preco INTEGER NOT NULL CHECK(preco >= 0),
            fabricante TEXT NOT NULL,
            quantidade INTEGER NOT NULL CHECK(quantidade >= 0)
        )""")
        self.conexao.commit()
        cursor.close()

    def adicionar(self, nome,sabor,preco,fabricante,quantidade):
        cursor = self.conexao.cursor()
        cursor.execute('INSERT INTO Picoles(nome,sabor,preco,fabricante,quantidade) VALUES(?,?,?,?,?)', (nome, sabor, preco, fabricante, quantidade))
        if(cursor.rowcount > 0):
            id = cursor.lastrowid
        else:
            id = None
        self.conexao.commit()
        cursor.close()
        return id
    
    # retorna uma tupla contendo todos os campos, na mesma ordem de criação do banco
    def buscar(self, tipo_buscado, nome_busca):
        campos_validos = ['id', 'nome', 'sabor', 'preco', 'fabricante', 'quantidade']
        if tipo_buscado not in campos_validos:
            raise ValueError(f"Campo inválido: {tipo_buscado}")
    
        cursor = self.conexao.cursor()
        cursor.execute(f'SELECT * FROM Picoles WHERE {tipo_buscado} = ?', (nome_busca,))
        resultadoBusca = cursor.fetchall()
        cursor.close()
        return resultadoBusca
    
    def deletar(self, tipo_delete, info_delete):
        cursor = self.conexao.cursor()
        cursor.execute(f'DELETE FROM Picoles WHERE {tipo_delete} = ?', (info_delete,))
        self.conexao.commit()
        cursor.close()
        return
    
    def Modificar_info(self, id, categoria, item_novo):
        cursor = self.conexao.cursor()
        cursor.execute(f'UPDATE Picoles SET {categoria} = ? WHERE id = ?' , (item_novo, id))
        self.conexao.commit()
        cursor.close()
        return

    def Mostrar_tudo(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM Picoles")
        resultados = cursor.fetchall()
        cursor.close()
        return resultados
