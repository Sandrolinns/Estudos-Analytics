# Arquivos de exemplo do caderno
- `vendas/vendas-2026-01.xlsx` … `vendas-2026-12.xlsx`: 12 planilhas mensais, colunas Data · Filial · Vendedor · Produto · Quantidade · Preço unitário · Total. Vêm com «sujeira» de propósito: espaços e maiúsculas em Vendedor/Filial (~4 %), algumas datas como texto DD/MM/AAAA (~5 %), totais vazios (~1 %) e uma linha quebrada no final de março, julho e novembro (quantidade «dois», sem data).
- `precos/lista-ontem.xlsx` e `lista-hoje.xlsx`: hoje mudam P001 e P004, sai P009 e entra P011.
- `clientes.csv` (UTF-8, vírgula) e `clientes-antigo.csv` (latin-1, ponto e vírgula): 8 clientes com CNPJ, contato, e-mail, cidade e dívida.
- `notas-fiscais/nota-fiscal-000000NNN.pdf`: 12 notas fiscais com texto (número, data de emissão, cliente, CNPJ, itens, TOTAL).
- `desorganizada/`: 21 arquivos de tipos misturados, com datas diferentes e 2 duplicados exatos («documento (1).docx» e «relatório (2).pdf»).
- `contratos/`: 5 contratos em .txt, .docx e .pdf; cada um cita um CNPJ diferente.
- `modelo-carta.docx` (com `{{ data }}`, `{{ contato }}`, `{{ razao_social }}`, `{{ divida }}`) e `dados-cartas.xlsx` (6 clientes com dívida).
Dados fictícios da empresa Tecno Paulista Ltda. (CNPJ 34.567.890/0001-30).
