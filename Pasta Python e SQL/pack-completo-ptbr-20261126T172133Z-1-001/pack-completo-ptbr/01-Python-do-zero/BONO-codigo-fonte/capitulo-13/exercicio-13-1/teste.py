# teste.py — roda sozinho, sem mexer no menu
import logica

itens = ["café"]
assert logica.adicionar(itens, "pão") is True
assert logica.adicionar(itens, "pão") is False
assert logica.remover(itens, "queijo") is False
assert logica.ordenados(itens) == ["café", "pão"]
print("logica.py: tudo ok")
