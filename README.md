# Sistema de Gerenciamento de Picolés

Um sistema cliente-servidor para gerenciar um banco de dados de picolés, desenvolvido em Python com comunicação via sockets TCP.

## 🎯 Funcionalidades

- **Inserir**: Adicionar novos picolés ao banco de dados com nome, sabor, preço, fabricante e quantidade
- **Buscar**: Pesquisar picolés por ID, nome, sabor ou fabricante
- **Deletar**: Remover picolés do banco de dados
- **Modificar**: Atualizar informações de um picolé existente
- **Listar tudo**: Exibir todos os picolés cadastrados
- **Armazenamento**: Utiliza SQLite para persistência de dados

## 📋 Estrutura do Projeto

```
├── cliente.py          # Interface do cliente
├── servidor.py         # Servidor que processa requisições
├── database.py         # Gerenciador do banco de dados SQLite
├── comum.py            # Funções compartilhadas de comunicação
└── Picoles.db          # Banco de dados SQLite (criado automaticamente)
```

## 🛠️ Arquivos

### `cliente.py`
Interface de linha de comando para interação com o sistema. O cliente conecta-se ao servidor na porta 50000 e envia comandos codificados.

**Operações:**
- `1` - Inserir picolé
- `2` - Buscar picolé
- `3` - Deletar picolé
- `4` - Modificar informações
- `5` - Listar todos os picolés
- `6` - Sair

### `servidor.py`
Servidor TCP que gerencia conexões de clientes e processa requisições. Utiliza a classe `Database` para operações no banco de dados.

### `database.py`
Classe `Database` que encapsula todas as operações com SQLite:
- `adicionar()` - Insere novo picolé
- `buscar()` - Busca por campos específicos
- `deletar()` - Remove picolés
- `Modificar_info()` - Atualiza dados
- `Mostrar_tudo()` - Retorna todos os registros

### `comum.py`
Funções utilitárias para serialização de dados através de sockets:
- `montar_resposta_socket()` - Codifica strings com tamanho
- `receber_str_socket()` - Decodifica strings recebidas

## ⚙️ Requisitos

- Python 3.7+
- SQLite3 (incluído no Python)

## 🚀 Como Usar

### 1. Iniciar o Servidor

```bash
python servidor.py
```

O servidor iniciará escutando em `127.0.0.1:50000`

### 2. Iniciar o Cliente

Em outro terminal:

```bash
python cliente.py
```

### 3. Interagir com o Sistema

Siga o menu exibido para escolher a operação desejada.

## 📊 Formato de Dados

Os picolés são armazenados com os seguintes campos:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | INTEGER | Identificador único (autoincremento) |
| `nome` | TEXT | Nome do produto |
| `sabor` | TEXT | Sabor do picolé |
| `preco` | INTEGER | Preço em centavos (R$) |
| `fabricante` | TEXT | Fabricante do produto |
| `quantidade` | INTEGER | Quantidade em estoque |

## 📡 Protocolo de Comunicação

O cliente e servidor comunicam-se através de opcodes:

- `a` - Inserir
- `b` - Buscar
- `c` - Deletar
- `d` - Modificar
- `e` - Listar tudo
- `f` - Desconectar

## 🔒 Validações

- Preços não podem ser negativos
- Quantidades não podem ser negativas
- Campos obrigatórios: nome, sabor, preço, fabricante, quantidade

## 📝 Exemplo de Uso

```
-----------Bem vindo ao nosso sistema de gerenciamento de picolés-----------

Escolha uma ação:
    1 - Inserir
    2 - Buscar
    3 - Deletar
    4 - Modificar
    5 - Listas todos
    6 - Sair

O que deseja fazer: 1
Nome do Picolé: Picolé de Morango
Sabor do Picolé: Morango
Preço: R$ 5.50
Fabricante: Gelado
Quantidade: 100

Dado inserido com id 1
```

## 🐛 Tratamento de Erros

O sistema inclui tratamento para:
- Conexões perdidas
- Entradas inválidas do usuário
- Erros de banco de dados
- Timeouts de conexão

## 📄 Licença

Livre para uso e modificação.
