from app.database.sqlite_database import conectar
from app.models.personagem import Personagem

from app.schemas.personagem_schema import PersonagemSchema

def listar_personagens():
     conexao = conectar()
     cursor = conexao.cursor()

     cursor.execute("SELECT * FROM personagens")

     personagns = cursor.fetchall()

     conexao.close()

     return [dict(personagem) for personagem in personagns]

def criar_personagem(personagem):
    conexao = conectar()
    cursor = conexao.cursor()

    # 1. Verifica se o personagem já existe
    cursor.execute(
        """
        SELECT id FROM personagens
        WHERE nome = ? AND raca = ? AND classe = ?
        """,
        (
            personagem.nome,
            personagem.raca,
            personagem.classe
        )
    )

    personagem_existente = cursor.fetchone()

    # 2. Se encontrou, não cria novamente
    if personagem_existente is not None:
        conexao.close()
        return None

    # 3. Se não encontrou, cria normalmente
    cursor.execute(
        """
                INSERT INTO personagens (
                    nome,
                    raca,
                    classe,
                    idade,
                    dano,
                    vida,
                    vida_maxima,
                    mana,
                    chance_critico
                
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
                (
                    personagem.nome,
                    personagem.raca,
                    personagem.classe,
                    personagem.idade,
                    personagem.dano,
                    personagem.vida,
                    personagem.vida,
                    personagem.mana,
                    personagem.chance_critico
                )
    )

    conexao.commit()
    personagem_id = cursor.lastrowid

    conexao.close()

    return{
        "id": personagem_id,
        "nome": personagem.nome,
        "raca": personagem.raca,
        "classe": personagem.classe,
        "idade": personagem.idade,
        "dano": personagem.dano,
        "vida": personagem.vida,
        "vida_maxima": personagem.vida,
        "mana": personagem.mana,
        "chance_critico": personagem.chance_critico
    }

    
        

def obter_personagem_por_id(id: int):
     conexao = conectar()
     cursor = conexao.cursor()

     cursor.execute(
         
         "SELECT * FROM personagens WHERE ID = ?",
            (id,)
    )

     personagem = cursor.fetchone()

     conexao.close()

     if personagem is None:
         return None

     return Personagem(
        id=personagem["id"],
        nome=personagem["nome"],
        raca=personagem["raca"],
        classe=personagem["classe"],
        idade=personagem["idade"],
        dano=personagem["dano"],
        vida=personagem["vida"],
        vida_maxima=personagem["vida_maxima"],
        mana=personagem["mana"],
        chance_critico=personagem["chance_critico"]
     )
        
        
def atualizar_personagem(id: int, dados:PersonagemSchema):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE personagens
            SET nome = ?,
                raca = ?,
                classe = ?,
                idade = ?,
                dano = ?,
                vida = ?,
                mana = ?,
                chance_critico = ?
        WHERE id = ?
        """,
        (
          dados.nome,
          dados.raca,
          dados.classe,
          dados.idade,
          dados.dano,
          dados.vida,
          dados.mana,
          dados.chance_critico,
          id
        )
    )

    conexao.commit()

    if cursor.rowcount == 0:
        conexao.close()
        return None

    conexao.close()

    return obter_personagem_por_id(id)

def atualizar_vida_personagem(id: int, nova_vida: int):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        """
        UPDATE personagens
        SET vida = ?
        WHERE id = ?
        """,
        (
            nova_vida,
            id
        )
    )

    conexao.commit()
    conexao.close()

def deletar_personagem(id: int):
    personagem = obter_personagem_por_id(id)

    if personagem is None:
        return None

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM personagens WHERE id = ?",
            (id,)
        )

    conexao.commit()
    conexao.close()

    return personagem
