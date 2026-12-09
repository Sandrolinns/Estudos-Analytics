# Segunda-feira: abre-se o livro do dia
with open("ocorrencias.txt", "w", encoding="utf-8") as livro:
    livro.write("07:50 Chegou o técnico do gás para o apto 32\n")
    livro.write("09:15 Encomenda para o apto 51, a vizinha vai retirar\n")

# Mais tarde: acrescentam-se ocorrências sem apagar as anteriores
with open("ocorrencias.txt", "a", encoding="utf-8") as livro:
    livro.write("14:30 Reclamação de barulho no apto 23\n")
    livro.write("18:05 Queimou a lâmpada do hall, a administradora foi avisada\n")

with open("ocorrencias.txt", encoding="utf-8") as livro:
    ocorrencias = livro.readlines()

print(f"Ocorrências do dia: {len(ocorrencias)}")
for linha in ocorrencias:
    hora = linha[:5]
    detalhe = linha[6:].strip()
    print(f"  [{hora}] {detalhe}")
print("Última:", ocorrencias[-1].strip())
