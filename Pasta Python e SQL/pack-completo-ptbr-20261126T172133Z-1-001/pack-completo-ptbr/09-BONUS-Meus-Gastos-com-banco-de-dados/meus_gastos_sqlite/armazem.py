# armazem.py — salvar e consultar os gastos em gastos.db (SQLite)
import csv
import sqlite3
from contextlib import closing

from modelos import Gasto

BASE = "gastos.db"


def conectar():
    conexao = sqlite3.connect(BASE)
    conexao.row_factory = sqlite3.Row       # linhas lidas pelo nome
    return conexao


def executar(sql, parametros=()):
    """Para INSERT, UPDATE e DELETE: executa, confirma e fecha."""
    with closing(conectar()) as conexao:
        cursor = conexao.execute(sql, parametros)
        conexao.commit()
        return cursor


def consultar(sql, parametros=()):
    """Para SELECT: devolve a lista de linhas."""
    with closing(conectar()) as conexao:
        return conexao.execute(sql, parametros).fetchall()


def criar_tabela():
    with closing(conectar()) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS gastos (
                id          INTEGER PRIMARY KEY,
                data        TEXT NOT NULL,
                categoria   TEXT NOT NULL CONSTRAINT categoria_valida CHECK (
                    categoria IN ('comida', 'transporte', 'casa',
                                  'lazer', 'saude', 'outros')),
                valor       REAL NOT NULL CHECK (valor > 0),
                descricao   TEXT
            )""")
        conexao.commit()


def de_linha(linha):
    return Gasto(linha["data"], linha["categoria"], linha["valor"],
                 linha["descricao"], linha["id"])


def adicionar(gasto):
    """Insere o gasto e devolve o id que o banco atribuiu."""
    cursor = executar(
        "INSERT INTO gastos (data, categoria, valor, descricao) "
        "VALUES (?, ?, ?, ?)",
        (gasto.data, gasto.categoria, gasto.valor, gasto.descricao))
    return cursor.lastrowid


def adicionar_varios(gastos):
    """Insere muitos gastos numa única transação: todos ou nenhum."""
    linhas = [(g.data, g.categoria, g.valor, g.descricao) for g in gastos]
    with closing(conectar()) as conexao:
        conexao.executemany(
            "INSERT INTO gastos (data, categoria, valor, descricao) "
            "VALUES (?, ?, ?, ?)", linhas)
        conexao.commit()


def listar(mes="", categoria=""):
    """Gastos do mês ("AAAA-MM") e da categoria pedidos; "" = sem filtro."""
    linhas = consultar(
        """SELECT * FROM gastos
           WHERE data LIKE ? || '%'
             AND (? = '' OR categoria = ?)
           ORDER BY data, id""",
        (mes, categoria, categoria))
    return [de_linha(linha) for linha in linhas]


def obter(id_gasto):
    """O gasto com esse id, ou None se não existir."""
    linhas = consultar("SELECT * FROM gastos WHERE id = ?", (id_gasto,))
    if linhas:
        return de_linha(linhas[0])
    return None


def contar():
    return consultar("SELECT COUNT(*) FROM gastos")[0][0]


def atualizar(gasto):
    """Salva os dados novos do gasto; devolve quantas linhas mudou."""
    cursor = executar(
        "UPDATE gastos SET data = ?, categoria = ?, valor = ?, "
        "descricao = ? WHERE id = ?",
        (gasto.data, gasto.categoria, gasto.valor, gasto.descricao,
         gasto.id))
    return cursor.rowcount


def excluir(id_gasto):
    """Exclui o gasto; devolve 1 se excluiu e 0 se esse id não existia."""
    return executar("DELETE FROM gastos WHERE id = ?", (id_gasto,)).rowcount


def exportar_csv(nome="gastos.csv"):
    """Grava todos os gastos num CSV e devolve quantos gravou."""
    gastos = listar()
    with open(nome, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["data", "categoria", "valor", "descricao"])
        for g in gastos:
            escritor.writerow([g.data, g.categoria, g.valor, g.descricao])
    return len(gastos)
