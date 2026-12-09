-- =====================================================================
-- Caderno de prática de SQL — Soluções dos 50 exercícios
-- Loja do Estudante · tiendadelestudiante.com · Edição em português do Brasil
-- Banco: CerradoTech (carregue o cerradotech.sql ou abra o cerradotech.db antes de executar).
--
-- Como usar: resolva cada exercício você mesmo primeiro; depois copie a solução
-- para a sua ferramenta (sqlite.org/fiddle, sqliteonline.com ou DB Browser) e
-- compare o resultado com o seu.
--
-- ATENÇÃO: os exercícios 40 a 45 (Bloco 7) criam tabelas e alteram dados.
-- Execute-os numa cópia, ou recarregue o cerradotech.sql quando terminar.
-- Três comandos falham de propósito (marcados «ERRO ESPERADO»): mostram
-- como o banco recusa dados inválidos.
-- Uso pessoal e em sala de aula. Proibida a revenda e a redistribuição.
-- =====================================================================

PRAGMA foreign_keys = ON;


-- #####################################################################
-- Bloco 1 — SELECT sobre uma tabela
-- #####################################################################

-- Exercício 1 ★ — O catálogo do mais caro ao mais barato
SELECT nome AS produto, preco
FROM produtos
ORDER BY preco DESC;

-- Exercício 2 ★ — Funcionários por filial e salário
SELECT nome, sobrenome, filial_id, salario
FROM funcionarios
ORDER BY filial_id ASC, salario DESC;

-- Exercício 3 ★ — Estados onde há clientes
SELECT DISTINCT estado
FROM clientes
ORDER BY estado;

-- Exercício 4 ★ — A segunda página de pedidos
SELECT id, data, status
FROM pedidos
ORDER BY id
LIMIT 5 OFFSET 5;

-- Exercício 5 ★ — Os três produtos com mais estoque (e a armadilha do LIMIT)
SELECT nome, estoque
FROM produtos
ORDER BY estoque DESC
LIMIT 3;
SELECT nome, estoque
FROM produtos
LIMIT 3;

-- Exercício 6 ★ — Status que existem nos pedidos
SELECT DISTINCT status AS status_pedido
FROM pedidos
ORDER BY status_pedido;


-- #####################################################################
-- Bloco 2 — Filtros com WHERE
-- #####################################################################

-- Exercício 7 ★ — Produtos entre 200 e 600 reais
SELECT nome, preco
FROM produtos
WHERE preco >= 200 AND preco <= 600
ORDER BY preco;
SELECT nome, preco
FROM produtos
WHERE preco BETWEEN 200 AND 600
ORDER BY preco;

-- Exercício 8 ★ — Ativos em Monitores, Redes e Áudio
SELECT nome, categoria_id, preco
FROM produtos
WHERE ativo = 1 AND categoria_id IN (2, 6, 7)
ORDER BY categoria_id, preco DESC;

-- Exercício 9 ★ — Sobrenomes com G ou terminados em «es»
SELECT nome, sobrenome
FROM clientes
WHERE sobrenome LIKE 'G%' OR sobrenome LIKE '%es'
ORDER BY sobrenome;

-- Exercício 10 ★ — Quem manda nas filiais 1 e 2
SELECT nome, sobrenome, cargo, filial_id
FROM funcionarios
WHERE NOT cargo = 'vendedor' AND (filial_id = 1 OR filial_id = 2)
ORDER BY filial_id, sobrenome;
SELECT nome, sobrenome, cargo, filial_id
FROM funcionarios
WHERE NOT cargo = 'vendedor' AND filial_id = 1 OR filial_id = 2
ORDER BY filial_id, sobrenome;

-- Exercício 11 ★ — Clientes sem e-mail
SELECT id, nome, sobrenome
FROM clientes
WHERE email IS NULL;
SELECT id, nome, sobrenome
FROM clientes
WHERE email = NULL;

-- Exercício 12 ★ — Pedidos de março de 2025 que não foram cancelados
SELECT id, data, status, canal
FROM pedidos
WHERE data BETWEEN '2025-03-01' AND '2025-03-31'
  AND status <> 'cancelado';
SELECT id, data, status, canal
FROM pedidos
WHERE strftime('%Y-%m', data) = '2025-03'
  AND status <> 'cancelado';


-- #####################################################################
-- Bloco 3 — Expressões, funções e datas
-- #####################################################################

-- Exercício 13 ★ — Sobrenome e nome numa coluna só
SELECT UPPER(sobrenome) || ', ' || nome AS nome_completo, cpf
FROM clientes
ORDER BY id;

-- Exercício 14 ★ — Mês de cada pedido
SELECT id, data, strftime('%Y-%m', data) AS mes, strftime('%d', data) AS dia
FROM pedidos
WHERE strftime('%m', data) = '03';

-- Exercício 15 ★★ — Preço com ICMS e faixa
SELECT nome, preco,
       ROUND(preco * 1.18, 2) AS preco_icms,
       CASE WHEN preco < 200  THEN 'econômico'
            WHEN preco < 1200 THEN 'médio'
            ELSE 'premium'
       END AS faixa
FROM produtos
ORDER BY preco;

-- Exercício 16 ★ — Clientes sem e-mail visível
SELECT nome, sobrenome, COALESCE(email, 'sem e-mail') AS email
FROM clientes
ORDER BY id;

-- Exercício 17 ★★ — Tempo de casa de cada funcionário
SELECT nome || ' ' || sobrenome AS funcionario, data_admissao,
       ROUND((julianday('2025-12-31') - julianday(data_admissao)) / 365.25, 1) AS tempo_casa
FROM funcionarios
ORDER BY data_admissao;


-- #####################################################################
-- Bloco 4 — Agregação, GROUP BY e HAVING
-- #####################################################################

-- Exercício 18 ★★ — Produtos e preço médio por categoria
SELECT c.nome AS categoria, COUNT(*) AS quantidade, ROUND(AVG(p.preco)) AS media
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
GROUP BY c.nome
ORDER BY quantidade DESC, categoria;

-- Exercício 19 ★★ — Três jeitos de contar clientes
SELECT COUNT(*) AS clientes,
       COUNT(email) AS com_email,
       COUNT(*) - COUNT(email) AS sem_email,
       COUNT(DISTINCT estado) AS estados
FROM clientes;

-- Exercício 20 ★★ — Faturamento por filial e mês
SELECT p.filial_id, strftime('%Y-%m', p.data) AS mes,
       SUM(i.quantidade * i.preco_unitario) AS faturamento
FROM pedidos p
JOIN pedido_itens i ON i.pedido_id = p.id
WHERE p.status <> 'cancelado'
  AND p.data BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY p.filial_id, mes
ORDER BY mes, p.filial_id;

-- Exercício 21 ★★ — Pedidos por status
SELECT status, COUNT(*) AS pedidos
FROM pedidos
GROUP BY status
ORDER BY pedidos DESC;

-- Exercício 22 ★★ — Categorias grandes e caras
SELECT c.nome AS categoria, COUNT(*) AS ativos, ROUND(AVG(p.preco)) AS media
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
WHERE p.ativo = 1
GROUP BY c.nome
HAVING COUNT(*) > 3 AND AVG(p.preco) > 320;

-- Exercício 23 ★★ — Ticket médio por canal
SELECT p.canal,
       COUNT(DISTINCT p.id) AS pedidos,
       SUM(i.quantidade * i.preco_unitario) AS faturamento,
       ROUND(SUM(i.quantidade * i.preco_unitario) * 1.0 / COUNT(DISTINCT p.id)) AS ticket_medio
FROM pedidos p
JOIN pedido_itens i ON i.pedido_id = p.id
WHERE p.status <> 'cancelado'
GROUP BY p.canal;

-- Exercício 24 ★★ — A consulta que o SQLite deixa passar
SELECT nome, categoria_id, MAX(preco) FROM produtos GROUP BY categoria_id;
SELECT p.nome, p.categoria_id, p.preco
FROM produtos p
WHERE p.preco = (SELECT MAX(preco) FROM produtos x
                 WHERE x.categoria_id = p.categoria_id)
ORDER BY p.categoria_id;


-- #####################################################################
-- Bloco 5 — JOIN: combinar tabelas
-- #####################################################################

-- Exercício 25 ★★ — Pedidos com cliente e filial
SELECT p.id, p.data,
       c.nome || ' ' || c.sobrenome AS cliente,
       f.nome AS filial
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN filiais f ON f.id = p.filial_id
ORDER BY p.id;

-- Exercício 26 ★★ — Itens com produto e categoria
SELECT i.pedido_id, pr.nome AS produto, c.nome AS categoria, i.quantidade
FROM pedido_itens i
JOIN produtos pr ON pr.id = i.produto_id
JOIN categorias c ON c.id = pr.categoria_id
ORDER BY i.pedido_id, i.id;

-- Exercício 27 ★★ — Detalhe do pedido 17
SELECT pr.nome AS produto, i.quantidade, i.preco_unitario,
       i.quantidade * i.preco_unitario AS subtotal
FROM pedido_itens i
JOIN produtos pr ON pr.id = i.produto_id
WHERE i.pedido_id = 17;

-- Exercício 28 ★★ — Vendedor de cada pedido, incluindo os do site
SELECT p.id, p.data, p.canal,
       COALESCE(f.nome || ' ' || f.sobrenome, 'venda pelo site') AS vendedor
FROM pedidos p
LEFT JOIN funcionarios f ON f.id = p.funcionario_id
ORDER BY p.id;

-- Exercício 29 ★★ — Clientes com a sua quantidade de pedidos, incluindo os de zero
SELECT c.id, c.nome || ' ' || c.sobrenome AS cliente, COUNT(p.id) AS pedidos
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id, cliente
ORDER BY pedidos DESC, c.id;

-- Exercício 30 ★★ — Produtos que nunca foram vendidos
SELECT pr.id, pr.nome, pr.ativo
FROM produtos pr
LEFT JOIN pedido_itens i ON i.produto_id = pr.id
WHERE i.id IS NULL;

-- Exercício 31 ★★ — Cada funcionário com o seu chefe
SELECT f.nome || ' ' || f.sobrenome AS funcionario, f.cargo,
       c.nome || ' ' || c.sobrenome AS chefe
FROM funcionarios f
LEFT JOIN funcionarios c ON c.id = f.chefe_id
ORDER BY f.id;

-- Exercício 32 ★★ — Contar o produto cartesiano
SELECT COUNT(*) AS linhas FROM produtos CROSS JOIN filiais;
SELECT COUNT(*) AS linhas, SUM(i.quantidade * i.preco_unitario) AS total
FROM pedidos p, pedido_itens i;                       -- sem ON: 3680 linhas, 5717600
SELECT COUNT(*) AS linhas, SUM(i.quantidade * i.preco_unitario) AS total
FROM pedidos p JOIN pedido_itens i ON i.pedido_id = p.id;   -- 92 linhas, 142940


-- #####################################################################
-- Bloco 6 — Subconsultas e CTE
-- #####################################################################

-- Exercício 33 ★★ — Produtos mais caros que a média
SELECT nome, preco
FROM produtos
WHERE preco > (SELECT AVG(preco) FROM produtos)
ORDER BY preco DESC;

-- Exercício 34 ★★ — O pedido mais caro que não foi cancelado
SELECT p.id, p.data, c.sobrenome,
       SUM(pi.quantidade * pi.preco_unitario) AS total
FROM pedidos p
JOIN clientes c ON c.id = p.cliente_id
JOIN pedido_itens pi ON pi.pedido_id = p.id
WHERE p.status <> 'cancelado'
GROUP BY p.id, p.data, c.sobrenome
HAVING SUM(pi.quantidade * pi.preco_unitario) = (
    SELECT MAX(total)
    FROM (SELECT SUM(pi2.quantidade * pi2.preco_unitario) AS total
          FROM pedidos p2
          JOIN pedido_itens pi2 ON pi2.pedido_id = p2.id
          WHERE p2.status <> 'cancelado'
          GROUP BY p2.id));

-- Exercício 35 ★★ — Clientes que compraram Notebooks, de três jeitos
-- 1) IN
SELECT id, nome, sobrenome
FROM clientes
WHERE id IN (SELECT p.cliente_id
             FROM pedidos p
             JOIN pedido_itens pi ON pi.pedido_id = p.id
             JOIN produtos pr ON pr.id = pi.produto_id
             JOIN categorias c ON c.id = pr.categoria_id
             WHERE c.nome = 'Notebooks')
ORDER BY sobrenome;
-- 2) EXISTS (correlacionada por cl.id)
SELECT cl.id, cl.nome, cl.sobrenome
FROM clientes cl
WHERE EXISTS (SELECT 1
              FROM pedidos p
              JOIN pedido_itens pi ON pi.pedido_id = p.id
              JOIN produtos pr ON pr.id = pi.produto_id
              JOIN categorias c ON c.id = pr.categoria_id
              WHERE c.nome = 'Notebooks' AND p.cliente_id = cl.id)
ORDER BY cl.sobrenome;
-- 3) JOIN + DISTINCT
SELECT DISTINCT cl.id, cl.nome, cl.sobrenome
FROM clientes cl
JOIN pedidos p ON p.cliente_id = cl.id
JOIN pedido_itens pi ON pi.pedido_id = p.id
JOIN produtos pr ON pr.id = pi.produto_id
JOIN categorias c ON c.id = pr.categoria_id
WHERE c.nome = 'Notebooks'
ORDER BY cl.sobrenome;

-- Exercício 36 ★★ — Clientes que nunca compraram: NOT IN contra NOT EXISTS
-- a) NOT IN (funciona: cliente_id é NOT NULL)
SELECT id, nome, sobrenome
FROM clientes
WHERE id NOT IN (SELECT cliente_id FROM pedidos)
ORDER BY id;
-- b) NOT EXISTS
SELECT c.id, c.nome, c.sobrenome
FROM clientes c
WHERE NOT EXISTS (SELECT 1 FROM pedidos p WHERE p.cliente_id = c.id)
ORDER BY c.id;
-- c) A armadilha: funcionario_id é NULL nos 12 pedidos do site
SELECT id, nome, sobrenome
FROM funcionarios
WHERE id NOT IN (SELECT funcionario_id FROM pedidos);

-- Exercício 37 ★★★ — Clientes com mais pedidos que a média
SELECT c.nome, c.sobrenome, t.qtd_pedidos
FROM (SELECT cliente_id, COUNT(*) AS qtd_pedidos
      FROM pedidos
      GROUP BY cliente_id) AS t
JOIN clientes c ON c.id = t.cliente_id
WHERE t.qtd_pedidos > (SELECT AVG(n)
                       FROM (SELECT COUNT(*) AS n
                             FROM pedidos
                             GROUP BY cliente_id))
ORDER BY t.qtd_pedidos DESC, c.sobrenome;

-- Exercício 38 ★★★ — O produto mais caro de cada categoria, de dois jeitos
-- 1) Correlacionada
SELECT c.nome AS categoria, p.nome AS produto, p.preco
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
WHERE p.preco = (SELECT MAX(p2.preco)
                 FROM produtos p2
                 WHERE p2.categoria_id = p.categoria_id)
ORDER BY p.preco DESC;
-- 2) JOIN contra o agregado
SELECT c.nome AS categoria, p.nome AS produto, p.preco
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
JOIN (SELECT categoria_id, MAX(preco) AS maximo
      FROM produtos
      GROUP BY categoria_id) m
  ON m.categoria_id = p.categoria_id AND m.maximo = p.preco
ORDER BY p.preco DESC;

-- Exercício 39 ★★★ — Filiais que faturam mais que a média, com CTE
WITH fat AS (
    SELECT f.nome AS filial,
           SUM(pi.quantidade * pi.preco_unitario) AS total
    FROM pedidos p
    JOIN filiais f ON f.id = p.filial_id
    JOIN pedido_itens pi ON pi.pedido_id = p.id
    WHERE p.status <> 'cancelado'
    GROUP BY f.nome
)
SELECT filial, total
FROM fat
WHERE total > (SELECT AVG(total) FROM fat)
ORDER BY total DESC;


-- #####################################################################
-- Bloco 7 — DDL, DML e transações
-- #####################################################################

-- Exercício 40 ★★ — Criar a tabela de devoluções
CREATE TABLE devolucoes (
    id             INTEGER PRIMARY KEY NOT NULL,
    pedido_item_id INTEGER NOT NULL REFERENCES pedido_itens(id) ON DELETE CASCADE,
    data           TEXT    NOT NULL DEFAULT (date('now')),
    motivo         TEXT    NOT NULL,
    quantidade     INTEGER NOT NULL CHECK (quantidade > 0)
);

INSERT INTO devolucoes (pedido_item_id, data, motivo, quantidade) VALUES
  (2, '2025-01-20', 'Não liga', 1),
  (5, '2025-02-01', 'Troca de modelo', 2);

INSERT INTO devolucoes (pedido_item_id, data, motivo, quantidade)
VALUES (2, '2025-01-21', 'Defeito', 0);     -- ERRO ESPERADO: CHECK constraint failed: quantidade > 0
INSERT INTO devolucoes (pedido_item_id, data, motivo, quantidade)
VALUES (999, '2025-01-21', 'Defeito', 1);   -- ERRO ESPERADO: FOREIGN KEY constraint failed

SELECT * FROM devolucoes;

-- Exercício 41 ★★ — Uma tabela de produtos premium com INSERT ... SELECT
CREATE TABLE produtos_premium (
    id    INTEGER PRIMARY KEY NOT NULL,
    nome  TEXT    NOT NULL,
    preco INTEGER NOT NULL CHECK (preco > 0)
);

INSERT INTO produtos_premium (id, nome, preco)
SELECT id, nome, preco
FROM produtos
WHERE preco >= 2000 AND ativo = 1;

SELECT * FROM produtos_premium ORDER BY preco DESC;

-- Exercício 42 ★★ — Aumentar preços com condição e subconsulta
BEGIN;

SELECT p.id, p.nome, p.preco, p.estoque
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
WHERE c.nome = 'Periféricos' AND p.estoque < 20;

UPDATE produtos
SET preco = ROUND(preco * 1.10)
WHERE estoque < 20
  AND categoria_id = (SELECT id FROM categorias WHERE nome = 'Periféricos');

SELECT p.id, p.nome, p.preco, p.estoque
FROM produtos p
JOIN categorias c ON c.id = p.categoria_id
WHERE c.nome = 'Periféricos' AND p.estoque < 20;

ROLLBACK;  -- desfaz a alteração para continuar com o banco original (use COMMIT se quiser mantê-la)

-- Exercício 43 ★★ — Apagar pedidos cancelados antigos e os seus itens
BEGIN;

SELECT id, data, status,
       (SELECT COUNT(*) FROM pedido_itens WHERE pedido_id = pedidos.id) AS itens
FROM pedidos
WHERE status = 'cancelado' AND data < '2025-03-01';

SELECT (SELECT COUNT(*) FROM pedidos) AS pedidos,
       (SELECT COUNT(*) FROM pedido_itens) AS itens;

DELETE FROM pedidos
WHERE status = 'cancelado' AND data < '2025-03-01';

SELECT (SELECT COUNT(*) FROM pedidos) AS pedidos,
       (SELECT COUNT(*) FROM pedido_itens) AS itens;

ROLLBACK;  -- desfaz a alteração para continuar com o banco original (use COMMIT se quiser mantê-la)

-- Exercício 44 ★★ — Acrescentar uma coluna e preencher parte dela
ALTER TABLE clientes ADD COLUMN telefone TEXT;

UPDATE clientes SET telefone = '(21) 4000-0001' WHERE id = 1;
UPDATE clientes SET telefone = '(51) 3400-0002' WHERE estado = 'RS';

SELECT COUNT(*) AS total, COUNT(telefone) AS com_telefone FROM clientes;

SELECT id, nome, sobrenome, estado, telefone
FROM clientes
WHERE telefone IS NOT NULL;

-- Exercício 45 ★★ — Registrar um pedido com dois itens numa transação
BEGIN;
INSERT INTO pedidos (id, cliente_id, funcionario_id, filial_id, data, status, canal)
VALUES (41, 5, 8, 1, '2025-12-22', 'pago', 'loja');

INSERT INTO pedido_itens (pedido_id, produto_id, quantidade, preco_unitario) VALUES
  (41, 10, 2, (SELECT preco FROM produtos WHERE id = 10)),
  (41, 23, 1, (SELECT preco FROM produtos WHERE id = 23));

UPDATE produtos SET estoque = estoque - 2 WHERE id = 10;
UPDATE produtos SET estoque = estoque - 1 WHERE id = 23;
COMMIT;

SELECT id, nome, estoque FROM produtos WHERE id IN (10, 23);
-- Segunda rodada, com quantidade 0 no primeiro item
BEGIN;
INSERT INTO pedidos (id, cliente_id, funcionario_id, filial_id, data, status, canal)
VALUES (42, 5, 8, 1, '2025-12-22', 'pago', 'loja');
INSERT INTO pedido_itens (pedido_id, produto_id, quantidade, preco_unitario) VALUES
  (42, 10, 0, 109),      -- ERRO ESPERADO: CHECK constraint failed: quantidade > 0
  (42, 23, 1, 309);
ROLLBACK;
SELECT COUNT(*) AS pedidos FROM pedidos WHERE id = 42;


-- #####################################################################
-- Bloco 8 — Views, índices e funções de janela
-- #####################################################################

-- Exercício 46 ★★★ — Uma view de vendas mensais por filial
CREATE VIEW v_vendas_mensais AS
SELECT f.nome AS filial,
       strftime('%Y-%m', p.data) AS mes,
       SUM(pi.quantidade * pi.preco_unitario) AS total
FROM pedidos p
JOIN filiais f ON f.id = p.filial_id
JOIN pedido_itens pi ON pi.pedido_id = p.id
WHERE p.status <> 'cancelado'
GROUP BY f.nome, strftime('%Y-%m', p.data);

SELECT filial, COUNT(*) AS meses_com_vendas, MAX(total) AS melhor_mes
FROM v_vendas_mensais
GROUP BY filial
ORDER BY meses_com_vendas DESC;

-- Exercício 47 ★★★ — Um índice sobre a data e o plano de execução
EXPLAIN QUERY PLAN
SELECT id, data, status FROM pedidos
WHERE data BETWEEN '2025-03-01' AND '2025-03-31';
-- antes do índice

CREATE INDEX idx_pedidos_data ON pedidos(data);

EXPLAIN QUERY PLAN
SELECT id, data, status FROM pedidos
WHERE data BETWEEN '2025-03-01' AND '2025-03-31';
-- depois do índice

EXPLAIN QUERY PLAN
SELECT id, data, status FROM pedidos
WHERE strftime('%Y', data) = '2025';

-- Exercício 48 ★★★ — Faturamento acumulado mês a mês
WITH mensal AS (
    SELECT strftime('%m', p.data) AS mes,
           SUM(pi.quantidade * pi.preco_unitario) AS total
    FROM pedidos p
    JOIN pedido_itens pi ON pi.pedido_id = p.id
    WHERE p.status <> 'cancelado'
    GROUP BY strftime('%m', p.data)
)
SELECT mes, total, SUM(total) OVER (ORDER BY mes) AS acumulado
FROM mensal
ORDER BY mes;

-- Exercício 49 ★★★ — Os 3 produtos mais vendidos de cada categoria
WITH vendas AS (
    SELECT c.nome AS categoria, pr.nome AS produto,
           SUM(pi.quantidade) AS unidades
    FROM pedido_itens pi
    JOIN pedidos p ON p.id = pi.pedido_id
    JOIN produtos pr ON pr.id = pi.produto_id
    JOIN categorias c ON c.id = pr.categoria_id
    WHERE p.status <> 'cancelado'
    GROUP BY c.nome, pr.nome
),
ranking AS (
    SELECT categoria, produto, unidades,
           RANK() OVER (PARTITION BY categoria ORDER BY unidades DESC) AS posicao
    FROM vendas
)
SELECT categoria, produto, unidades, posicao
FROM ranking
WHERE posicao <= 3
ORDER BY categoria, posicao, produto;
-- As três funções sobre Notebooks (repetimos a CTE vendas)
WITH vendas AS (
    SELECT c.nome AS categoria, pr.nome AS produto,
           SUM(pi.quantidade) AS unidades
    FROM pedido_itens pi
    JOIN pedidos p ON p.id = pi.pedido_id
    JOIN produtos pr ON pr.id = pi.produto_id
    JOIN categorias c ON c.id = pr.categoria_id
    WHERE p.status <> 'cancelado'
    GROUP BY c.nome, pr.nome
)
SELECT produto, unidades,
       RANK()       OVER (ORDER BY unidades DESC) AS rk,
       DENSE_RANK() OVER (ORDER BY unidades DESC) AS drk,
       ROW_NUMBER() OVER (ORDER BY unidades DESC) AS rn
FROM vendas WHERE categoria = 'Notebooks';

-- Exercício 50 ★★★ — Variação do faturamento em relação ao mês anterior
WITH mensal AS (
    SELECT strftime('%m', p.data) AS mes,
           SUM(pi.quantidade * pi.preco_unitario) AS total
    FROM pedidos p
    JOIN pedido_itens pi ON pi.pedido_id = p.id
    WHERE p.status <> 'cancelado'
    GROUP BY strftime('%m', p.data)
)
SELECT mes, total,
       LAG(total) OVER (ORDER BY mes) AS mes_anterior,
       total - LAG(total) OVER (ORDER BY mes) AS variacao,
       ROUND(100.0 * (total - LAG(total) OVER (ORDER BY mes))
             / LAG(total) OVER (ORDER BY mes), 1) AS var_pct
FROM mensal
ORDER BY mes;
