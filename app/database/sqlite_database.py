import sqlite3

def conectar():
    conexao = sqlite3.connect("rpg.db")
    conexao.row_factory = sqlite3.Row 
    return conexao

def criar_tabela():
    conexao = conectar()

    conexao.execute("""
    CREATE TABLE IF NOT EXISTS personagens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        raca TEXT NOT NULL,
        classe TEXT NOT NULL,
        idade INTEGER NOT NULL,
        vida INTEGER NOT NULL,
        vida_maxima INTEGER NOT NULL,
        dano INTEGER NOT NULL,
        mana INTEGER NOT NULL,
        chance_critico INTEGER NOT NULL 
    )
    """)

    conexao.commit()
    conexao.close()
