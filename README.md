# RPG API

API REST desenvolvida com Python e FastAPI para gerenciamento de personagens de RPG, incluindo um sistema de combate.

## Tecnologias

- Python
- FastAPI
- Pydantic
- pytest

## Funcionalidades

- Criar, listar, buscar por ID, atualizar e remover personagens
- Sistema de combate entre personagens
- Controle de vida máxima

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| POST | /personagens | Cria um personagem |
| GET | /personagens | Lista os personagens |
| GET | /personagens/{id} | Busca por ID |
| PUT | /personagens/{id} | Atualiza um personagem |
| DELETE | /personagens/{id} | Remove um personagem |
| POST | /combate | Executa um combate |

(Ajuste as rotas para as que você realmente criou.)

## Regras do combate

Explique em 2 ou 3 linhas como funciona: como o dano é calculado, o que acontece quando a vida chega a zero etc.

## Como executar

```bash
git clone https://github.com/Akioml/rpg-api.git
cd rpg-api
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A documentação interativa fica em http://localhost:8000/docs


## Próximos passos

- Persistência com banco de dados
- Autenticação

## Autor

Luiz Felipe Silva - [LinkedIn](https://www.linkedin.com/in/luizfsantossilva/)
