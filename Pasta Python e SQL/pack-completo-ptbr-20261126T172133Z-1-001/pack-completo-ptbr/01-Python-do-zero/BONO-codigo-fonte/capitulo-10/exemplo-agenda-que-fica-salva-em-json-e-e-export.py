# Capítulo 10 — Exemplo: Agenda que fica salva em JSON e é exportada para CSV

import csv
import json

ARQUIVO = "agenda.json"


def carregar_agenda():
    """Devolve a lista salva, ou uma lista vazia se não houver arquivo."""
    try:
        with open(ARQUIVO, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar_agenda(contatos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(contatos, arquivo, ensure_ascii=False, indent=2)


def exportar_csv(contatos, nome_arquivo="agenda.csv"):
    with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["nome", "telefone", "email"])
        escritor.writeheader()
        escritor.writerows(contatos)

agenda = carregar_agenda()
print(f"Contatos carregados: {len(agenda)}")

nome = input("Nome: ")
telefone = input("Telefone: ")
email = input("E-mail: ")
agenda.append({"nome": nome, "telefone": telefone, "email": email})

salvar_agenda(agenda)
exportar_csv(agenda)
print(f"Salvo. A agenda tem {len(agenda)} contatos; veja agenda.csv")
