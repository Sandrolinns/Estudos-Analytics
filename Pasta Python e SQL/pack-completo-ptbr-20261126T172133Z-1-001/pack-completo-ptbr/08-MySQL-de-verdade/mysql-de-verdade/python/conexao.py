"""Conexão com o banco CerradoTech para os scripts do capítulo 9.

A senha NUNCA fica escrita no código: ela é lida da variável de
ambiente MYSQL_SENHA ou pedida pelo teclado (uma vez só por execução).
No PowerShell, para a sessão atual:  $env:MYSQL_SENHA = "sua-senha"
"""
import getpass
import os

import mysql.connector

_senha = None


def conectar(banco="cerradotech"):
    global _senha
    if _senha is None:
        _senha = os.environ.get("MYSQL_SENHA") or getpass.getpass("Senha do MySQL: ")
    return mysql.connector.connect(
        host="127.0.0.1",
        port=int(os.environ.get("MYSQL_PORTA", "3306")),
        user=os.environ.get("MYSQL_USUARIO", "root"),
        password=_senha,
        database=banco,
    )
