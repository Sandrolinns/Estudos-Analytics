-- Soluções do «MySQL de verdade» · Loja do Estudante
-- Cada exercício parte do banco recém-carregado (cerradotech-mysql.sql).
-- Algumas soluções mostram um erro de propósito: a explicação está no livro.
-- Os exercícios 21 e 22 são de Python: estão na pasta python/.

USE cerradotech;

-- ============================================================
--  Exercício 1 ★ Ficha técnica do seu servidor
--  Capítulo 1 — Instalar o MySQL 9.7 LTS no Windows
-- ============================================================
SELECT VERSION() AS versao,
       @@port AS porta,
       CURRENT_USER() AS usuario,
       @@character_set_server AS charset,
       @@default_storage_engine AS motor;

SELECT COUNT(*) AS bancos_do_sistema
FROM information_schema.SCHEMATA;

-- ============================================================
--  Exercício 2 ★ Uma instrução de três, e para CSV
--  Capítulo 2 — Workbench em 15 minutos
-- ============================================================
SELECT COUNT(*) AS produtos FROM produtos;
SELECT id, nome, estoque
FROM produtos
WHERE ativo = TRUE AND estoque < 10
ORDER BY estoque, id;
SELECT COUNT(*) AS clientes FROM clientes;

-- ============================================================
--  Exercício 3 ★★ Um aumento que o safe updates deixa passar
--  Capítulo 2 — Workbench em 15 minutos
-- ============================================================
SET SQL_SAFE_UPDATES = 1;
UPDATE produtos SET preco = preco * 1.10 WHERE ativo = TRUE;
UPDATE produtos SET preco = preco * 1.10
WHERE categoria_id = 3 AND ativo = TRUE;
SELECT id, nome, preco
FROM produtos
WHERE categoria_id = 3
ORDER BY id;

-- ============================================================
--  Exercício 4 ★ A consulta de controle
--  Capítulo 3 — CerradoTech no MySQL
-- ============================================================
SELECT 'categorias' AS tabela, COUNT(*) AS linhas FROM categorias
UNION ALL SELECT 'produtos', COUNT(*) FROM produtos
UNION ALL SELECT 'filiais', COUNT(*) FROM filiais
UNION ALL SELECT 'funcionarios', COUNT(*) FROM funcionarios
UNION ALL SELECT 'clientes', COUNT(*) FROM clientes
UNION ALL SELECT 'pedidos', COUNT(*) FROM pedidos
UNION ALL SELECT 'pedido_itens', COUNT(*) FROM pedido_itens;

SELECT SUM(i.quantidade * i.preco_unitario) AS faturamento
FROM pedidos p
JOIN pedido_itens i ON i.pedido_id = p.id
WHERE p.status <> 'cancelado';

-- ============================================================
--  Exercício 5 ★★ Traduzir do caderno
--  Capítulo 3 — CerradoTech no MySQL
-- ============================================================
SELECT CONCAT(nome, ' ', sobrenome) AS funcionario,
       YEAR(data_admissao) AS ano,
       DATEDIFF('2025-12-31', data_admissao) AS dias
FROM funcionarios
WHERE YEAR(data_admissao) >= 2022
ORDER BY data_admissao;

-- ============================================================
--  Exercício 6 ★★★ Qual o MySQL aceita?
--  Capítulo 3 — CerradoTech no MySQL
-- ============================================================
SELECT c.id, c.sobrenome, COUNT(*) AS pedidos, MAX(p.data) AS ultimo
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id
ORDER BY pedidos DESC, c.id
LIMIT 4;

-- ============================================================
--  Capítulo 4 — Procedimentos e funções
-- ============================================================
-- ---------- Preparação (o que o capítulo monta antes dos exercícios) ----------
DELIMITER $$

-- ============================================================
--  CAPÍTULO 4 — PROCEDIMENTOS E FUNÇÕES
-- ============================================================

-- ------------------------------------------------------------
--  contar_produtos: o procedimento mais simples possível.
--  Uso: CALL contar_produtos();
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS contar_produtos$$
CREATE PROCEDURE contar_produtos()
BEGIN
  SELECT COUNT(*) AS produtos FROM produtos;
END$$

-- ------------------------------------------------------------
--  estoque_categoria: parâmetro IN (nome da categoria) e
--  OUT (unidades em estoque dos seus produtos ativos).
--  Uso: CALL estoque_categoria('Periféricos', @u);  SELECT @u;
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS estoque_categoria$$
CREATE PROCEDURE estoque_categoria(IN p_categoria VARCHAR(40), OUT p_unidades INT)
BEGIN
  SELECT SUM(p.estoque) INTO p_unidades
  FROM produtos p
  JOIN categorias c ON c.id = p.categoria_id
  WHERE c.nome = p_categoria AND p.ativo;
END$$

-- ------------------------------------------------------------
--  somar_icms: parâmetro INOUT. Entra um valor e sai com ICMS de 18 %
--  (alíquota padrão de SP; conta simplificada, imposto somado por fora).
--  Uso: SET @v = 109;  CALL somar_icms(@v);  SELECT @v;
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS somar_icms$$
CREATE PROCEDURE somar_icms(INOUT p_valor DECIMAL(12,2))
BEGIN
  SET p_valor = ROUND(p_valor * 1.18, 2);
END$$

-- ------------------------------------------------------------
--  classificar_cliente: DECLARE + IF / ELSEIF.
--  'ouro' a partir de R$ 8.000 em compras (sem cancelados),
--  'prata' se comprou alguma coisa, 'sem compras' se nunca comprou.
--  Uso: CALL classificar_cliente(2, @n);  SELECT @n;
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS classificar_cliente$$
CREATE PROCEDURE classificar_cliente(IN p_cliente INT, OUT p_nivel VARCHAR(12))
BEGIN
  DECLARE v_total DECIMAL(12,2) DEFAULT 0;

  SELECT COALESCE(SUM(i.quantidade * i.preco_unitario), 0) INTO v_total
  FROM pedidos p
  JOIN pedido_itens i ON i.pedido_id = p.id
  WHERE p.cliente_id = p_cliente AND p.status <> 'cancelado';

  IF v_total >= 8000 THEN
    SET p_nivel = 'ouro';
  ELSEIF v_total > 0 THEN
    SET p_nivel = 'prata';
  ELSE
    SET p_nivel = 'sem compras';
  END IF;
END$$

-- ------------------------------------------------------------
--  canal_texto: instrução CASE. Esta versão já tem o ELSE que
--  no livro falta de propósito (sem ELSE, um valor que não
--  coincide dá o erro 1339 «Case not found for CASE statement»).
--  Uso: CALL canal_texto('site', @t);  SELECT @t;
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS canal_texto$$
CREATE PROCEDURE canal_texto(IN p_canal VARCHAR(10), OUT p_texto VARCHAR(30))
BEGIN
  CASE p_canal
    WHEN 'site' THEN SET p_texto = 'Venda online';
    WHEN 'loja' THEN SET p_texto = 'Venda no balcão';
    ELSE SET p_texto = 'Outro';
  END CASE;
END$$

-- ------------------------------------------------------------
--  registrar_pedido: cria um pedido pelo site com um item e baixa
--  o estoque, tudo numa transação. Se algo falhar (estoque que ficaria
--  negativo, produto inexistente, quantidade 0, o gatilho de controle
--  do capítulo 5...), o EXIT HANDLER faz ROLLBACK e o RESIGNAL
--  devolve o erro original: nenhum pedido fica pela metade.
--  Uso: CALL registrar_pedido(5, 1, 17, 3, @novo);  SELECT @novo;
-- ------------------------------------------------------------
DROP PROCEDURE IF EXISTS registrar_pedido$$
CREATE PROCEDURE registrar_pedido(
  IN  p_cliente_id  INT,
  IN  p_filial_id   INT,
  IN  p_produto_id  INT,
  IN  p_quantidade  INT,
  OUT p_pedido_id   INT)
BEGIN
  DECLARE v_preco DECIMAL(12,2);
  -- Se qualquer instrução abaixo der erro: desfazer e avisar
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  START TRANSACTION;
  -- Preço vigente: é copiado para o item (preço no momento da venda)
  SELECT preco INTO v_preco FROM produtos WHERE id = p_produto_id;
  -- Pedido pelo site: funcionario_id fica NULL
  INSERT INTO pedidos (cliente_id, filial_id, data, status, canal)
  VALUES (p_cliente_id, p_filial_id, CURDATE(), 'pendente', 'site');
  -- Id que o AUTO_INCREMENT acabou de gerar nesta conexão
  SET p_pedido_id = LAST_INSERT_ID();
  INSERT INTO pedido_itens (pedido_id, produto_id, quantidade, preco_unitario)
  VALUES (p_pedido_id, p_produto_id, p_quantidade, v_preco);
  -- Se o estoque ficasse negativo, o CHECK (estoque >= 0) corta aqui
  UPDATE produtos SET estoque = estoque - p_quantidade WHERE id = p_produto_id;
  COMMIT;
END$$

-- ------------------------------------------------------------
--  total_pedido: função que devolve o total de um pedido
--  (soma de quantidade * preco_unitario). READS SQL DATA porque lê
--  uma tabela sem modificá-la: sem essa característica, com o
--  log binário ativo, o MySQL dá o erro 1418.
--  Uso: SELECT id, total_pedido(id) AS total FROM pedidos;
-- ------------------------------------------------------------
DROP FUNCTION IF EXISTS total_pedido$$
CREATE FUNCTION total_pedido(p_id INT) RETURNS DECIMAL(12,2)
READS SQL DATA
BEGIN
  RETURN (SELECT SUM(quantidade * preco_unitario)
          FROM pedido_itens
          WHERE pedido_id = p_id);
END$$

DELIMITER ;


-- ============================================================
--  Exercício 7 ★ Resumo de um cliente com dois OUT
--  Capítulo 4 — Procedimentos e funções
-- ============================================================
DELIMITER $$
CREATE PROCEDURE resumo_cliente(
  IN  p_cliente INT,
  OUT p_pedidos INT,
  OUT p_total   DECIMAL(12,2))
BEGIN
  SELECT COUNT(DISTINCT p.id),
         COALESCE(SUM(i.quantidade * i.preco_unitario), 0)
  INTO p_pedidos, p_total
  FROM pedidos p
  JOIN pedido_itens i ON i.pedido_id = p.id
  WHERE p.cliente_id = p_cliente AND p.status <> 'cancelado';
END$$
DELIMITER ;

CALL resumo_cliente(2, @ped, @tot);
CALL resumo_cliente(20, @ped20, @tot20);
SELECT @ped, @tot, @ped20, @tot20;

-- ============================================================
--  Exercício 8 ★★ Uma função com CASE para o nível de estoque
--  Capítulo 4 — Procedimentos e funções
-- ============================================================
DELIMITER $$
CREATE FUNCTION nivel_estoque(p_estoque INT) RETURNS VARCHAR(10)
DETERMINISTIC NO SQL
BEGIN
  RETURN CASE
           WHEN p_estoque = 0  THEN 'esgotado'
           WHEN p_estoque < 10 THEN 'crítico'
           WHEN p_estoque < 30 THEN 'normal'
           ELSE 'sobrando'
         END;
END$$
DELIMITER ;

SELECT nivel_estoque(estoque) AS nivel, COUNT(*) AS produtos
FROM produtos
GROUP BY nivel
ORDER BY MIN(estoque);

-- ============================================================
--  Exercício 9 ★★ Quebrar o registrar_pedido de propósito
--  Capítulo 4 — Procedimentos e funções
-- ============================================================
SELECT (SELECT COUNT(*) FROM pedidos) AS pedidos,
       (SELECT COUNT(*) FROM pedido_itens) AS itens;
CALL registrar_pedido(12, 2, 99, 1, @x);
CALL registrar_pedido(12, 2, 17, 0, @x);
SELECT (SELECT COUNT(*) FROM pedidos) AS pedidos,
       (SELECT COUNT(*) FROM pedido_itens) AS itens;
CALL registrar_pedido(12, 2, 23, 1, @x);
SELECT @x;

-- ============================================================
--  Exercício 10 ★★★ Acrescentar um item a um pedido pendente
--  Capítulo 4 — Procedimentos e funções
-- ============================================================
DELIMITER $$
CREATE PROCEDURE adicionar_item(
  IN p_pedido INT, IN p_produto INT, IN p_quantidade INT)
BEGIN
  DECLARE v_status VARCHAR(10);
  DECLARE v_msg VARCHAR(100);
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    RESIGNAL;
  END;

  START TRANSACTION;
  SELECT status INTO v_status FROM pedidos WHERE id = p_pedido FOR UPDATE;
  IF v_status IS NULL OR v_status <> 'pendente' THEN
    SET v_msg = CONCAT('O pedido ', p_pedido, ' não está pendente');
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = v_msg;
  END IF;
  INSERT INTO pedido_itens (pedido_id, produto_id, quantidade, preco_unitario)
  SELECT p_pedido, id, p_quantidade, preco FROM produtos WHERE id = p_produto;
  UPDATE produtos SET estoque = estoque - p_quantidade WHERE id = p_produto;
  COMMIT;
END$$
DELIMITER ;
SELECT total_pedido(39) AS antes;
CALL adicionar_item(39, 10, 2);
SELECT total_pedido(39) AS depois,
       (SELECT estoque FROM produtos WHERE id = 10) AS estoque_10;
CALL adicionar_item(31, 10, 1);
CALL adicionar_item(99, 10, 1);

-- ============================================================
--  Exercício 11 ★ Emails sempre em minúsculas
--  Capítulo 5 — Gatilhos (triggers)
-- ============================================================
DELIMITER $$
CREATE TRIGGER clientes_bi_email
BEFORE INSERT ON clientes
FOR EACH ROW
BEGIN
  SET NEW.email = LOWER(TRIM(NEW.email));
END$$
DELIMITER ;

INSERT INTO clientes (nome, sobrenome, cpf, email, estado, data_cadastro)
VALUES ('Ana', 'Paz', '45123456201', '  Ana.Paz@Gmail.COM ', 'AM', '2025-12-01'),
       ('Bruno', 'Sosa', '45999888123', NULL, 'MT', '2025-12-02');

SELECT id, nome, email, CHAR_LENGTH(email) AS comprimento
FROM clientes WHERE id > 20;

-- ============================================================
--  Exercício 12 ★★ Pedido cancelado não reabre
--  Capítulo 5 — Gatilhos (triggers)
-- ============================================================
DELIMITER $$
CREATE TRIGGER pedidos_bu_status
BEFORE UPDATE ON pedidos
FOR EACH ROW
BEGIN
  IF OLD.status = 'cancelado' AND NEW.status <> 'cancelado' THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Um pedido cancelado não pode ser reaberto';
  END IF;
END$$
DELIMITER ;

UPDATE pedidos SET status = 'pendente' WHERE id = 9;
UPDATE pedidos SET status = 'pago' WHERE id = 40;
SELECT id, status FROM pedidos WHERE id IN (9, 40);

-- ============================================================
--  Exercício 13 ★★★ Auditar os pedidos apagados
--  Capítulo 5 — Gatilhos (triggers)
-- ============================================================
CREATE TABLE pedidos_apagados (
  pedido_id   INT           NOT NULL,
  cliente_id  INT           NOT NULL,
  total       DECIMAL(12,2),
  apagado_por VARCHAR(100)  NOT NULL
) ENGINE = InnoDB;

DELIMITER $$
CREATE TRIGGER pedidos_ad_auditoria
AFTER DELETE ON pedidos
FOR EACH ROW
BEGIN
  INSERT INTO pedidos_apagados (pedido_id, cliente_id, total, apagado_por)
  VALUES (OLD.id, OLD.cliente_id, total_pedido(OLD.id), CURRENT_USER());
END$$
DELIMITER ;

DELETE FROM pedidos WHERE id = 23;
SELECT * FROM pedidos_apagados;
DROP TRIGGER pedidos_ad_auditoria;
DELIMITER $$
CREATE TRIGGER pedidos_bd_auditoria
BEFORE DELETE ON pedidos
FOR EACH ROW
BEGIN
  INSERT INTO pedidos_apagados (pedido_id, cliente_id, total, apagado_por)
  VALUES (OLD.id, OLD.cliente_id, total_pedido(OLD.id), CURRENT_USER());
END$$
DELIMITER ;

DELETE FROM pedidos WHERE id = 36;
SELECT * FROM pedidos_apagados;
SELECT (SELECT COUNT(*) FROM pedidos) AS pedidos,
       (SELECT COUNT(*) FROM pedido_itens) AS itens;

-- ============================================================
--  Capítulo 6 — Usuários e permissões
-- ============================================================
-- ---------- Preparação (o que o capítulo monta antes dos exercícios) ----------
DROP USER IF EXISTS 'auditor'@'localhost', 'caixa1'@'localhost', 'caixa2'@'localhost';
DROP ROLE IF EXISTS 'papel_caixa';


-- ============================================================
--  Exercício 14 ★ Um auditor que só vê vendas
--  Capítulo 6 — Usuários e permissões
-- ============================================================
CREATE USER 'auditor'@'localhost' IDENTIFIED BY 'Auditor.2026';
GRANT SELECT ON cerradotech.pedidos      TO 'auditor'@'localhost';
GRANT SELECT ON cerradotech.pedido_itens TO 'auditor'@'localhost';
SHOW GRANTS FOR 'auditor'@'localhost';
SHOW TABLES;
SELECT SUM(i.quantidade * i.preco_unitario) AS faturado
FROM pedidos p JOIN pedido_itens i ON i.pedido_id = p.id
WHERE p.status <> 'cancelado' AND YEAR(p.data) = 2025;
SELECT nome, cpf FROM clientes;

-- ============================================================
--  Exercício 15 ★★ Um papel para os caixas
--  Capítulo 6 — Usuários e permissões
-- ============================================================
CREATE ROLE 'papel_caixa';
GRANT SELECT ON cerradotech.produtos TO 'papel_caixa';
GRANT EXECUTE ON PROCEDURE cerradotech.registrar_pedido TO 'papel_caixa';
CREATE USER 'caixa1'@'localhost' IDENTIFIED BY 'Caixa1.2026';
CREATE USER 'caixa2'@'localhost' IDENTIFIED BY 'Caixa2.2026';
GRANT 'papel_caixa' TO 'caixa1'@'localhost', 'caixa2'@'localhost';
SET DEFAULT ROLE 'papel_caixa' TO 'caixa1'@'localhost', 'caixa2'@'localhost';
REVOKE EXECUTE ON PROCEDURE cerradotech.registrar_pedido FROM 'papel_caixa';

-- ============================================================
--  Capítulo 7 — Consulta voando: EXPLAIN
-- ============================================================
-- ---------- Preparação (o que o capítulo monta antes dos exercícios) ----------
DROP TABLE IF EXISTS pedidos_grande;
CREATE TABLE pedidos_grande (
  id         INT AUTO_INCREMENT PRIMARY KEY,
  cliente_id INT           NOT NULL,
  filial_id  INT           NOT NULL,
  data       DATE          NOT NULL,
  status     ENUM('pendente','pago','enviado','cancelado') NOT NULL,
  total      DECIMAL(12,2) NOT NULL,
  codigo     CHAR(10)      NOT NULL
) ENGINE = InnoDB;
SET SESSION cte_max_recursion_depth = 200000;
INSERT INTO pedidos_grande (cliente_id, filial_id, data, status, total, codigo)
WITH RECURSIVE n AS (
  SELECT 1 AS i
  UNION ALL
  SELECT i + 1 FROM n WHERE i < 200000
)
SELECT 1 + CRC32(i) % 20, 1 + CRC32(i * 3) % 5,
       '2023-01-01' + INTERVAL CRC32(i * 7) % 1096 DAY,
       ELT(1 + CRC32(i * 13) % 8, 'pendente', 'pago', 'cancelado',
           'enviado', 'enviado', 'enviado', 'enviado', 'enviado'),
       80 + CRC32(i * 11) % 2400 * 4,
       CONCAT('CT', LPAD(i, 8, '0'))
FROM n;


-- ============================================================
--  Exercício 16 ★ Const, ref ou ALL
--  Capítulo 7 — Consulta voando: EXPLAIN
-- ============================================================
EXPLAIN SELECT * FROM clientes WHERE id = 5;
EXPLAIN SELECT * FROM clientes WHERE cpf = '40111222036';
EXPLAIN SELECT * FROM clientes WHERE estado = 'BA';

-- ============================================================
--  Exercício 17 ★★ A ordem das colunas
--  Capítulo 7 — Consulta voando: EXPLAIN
-- ============================================================
CREATE INDEX idx_fil_status ON pedidos_grande (filial_id, status);

EXPLAIN FORMAT=TRADITIONAL SELECT * FROM pedidos_grande
WHERE filial_id = 2 AND status = 'pendente';
EXPLAIN FORMAT=TRADITIONAL SELECT * FROM pedidos_grande
WHERE status = 'pendente' AND filial_id = 2;
EXPLAIN FORMAT=TRADITIONAL SELECT * FROM pedidos_grande
WHERE status = 'pendente';
EXPLAIN FORMAT=TRADITIONAL SELECT * FROM pedidos_grande
WHERE filial_id = 2;

SELECT COUNT(*) AS pendentes_savassi FROM pedidos_grande
WHERE filial_id = 2 AND status = 'pendente';

-- ============================================================
--  Exercício 18 ★★★ O relatório que demora
--  Capítulo 7 — Consulta voando: EXPLAIN
-- ============================================================
CREATE INDEX idx_total ON pedidos_grande (total);

EXPLAIN ANALYZE
SELECT id, data, total FROM pedidos_grande WHERE total * 1.18 > 11300;

EXPLAIN ANALYZE
SELECT id, data, total FROM pedidos_grande WHERE total > 11300 / 1.18;

SELECT
  (SELECT COUNT(*) FROM pedidos_grande WHERE total * 1.18 > 11300) AS antes,
  (SELECT COUNT(*) FROM pedidos_grande WHERE total > 11300 / 1.18) AS depois;

-- ============================================================
--  Capítulo 8 — Importar, exportar e backup
-- ============================================================
-- ---------- Preparação (o que o capítulo monta antes dos exercícios) ----------
-- Antes, copie dados/precos-fornecedores.csv para a pasta do secure_file_priv
-- (SHOW VARIABLES LIKE 'secure_file_priv';) e troque o caminho se for outro.
DROP TABLE IF EXISTS precos_fornecedor;
CREATE TABLE precos_fornecedor (
  produto_id  INT,
  produto     VARCHAR(80),
  fornecedor  VARCHAR(60),
  preco_novo  DECIMAL(12,2),
  vigencia    DATE
);
LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 9.7/Uploads/precos-fornecedores.csv'
INTO TABLE precos_fornecedor
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ';' OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '
'
IGNORE 1 LINES
(produto_id, produto, fornecedor, @preco, @vigencia)
SET preco_novo = REPLACE(REPLACE(@preco, '.', ''), ',', '.'),
    vigencia   = STR_TO_DATE(@vigencia, '%d/%m/%Y');


-- ============================================================
--  Exercício 19 ★★ Aplicar a lista do fornecedor
--  Capítulo 8 — Importar, exportar e backup
-- ============================================================
SELECT pf.produto_id AS id, pf.produto
FROM precos_fornecedor pf
LEFT JOIN produtos p ON p.id = pf.produto_id
WHERE p.id IS NULL;

SELECT p.id, p.preco AS atual, pf.preco_novo AS novo,
       ROUND(100 * (pf.preco_novo / p.preco - 1), 1) AS aumento
FROM produtos p
JOIN precos_fornecedor pf ON pf.produto_id = p.id
ORDER BY aumento, p.id;

UPDATE produtos p
JOIN precos_fornecedor pf ON pf.produto_id = p.id
SET p.preco = pf.preco_novo;

SELECT ROW_COUNT() AS alterados;

-- ============================================================
--  Exercício 20 ★★★ Um CSV que o Excel abra direito
--  Capítulo 8 — Importar, exportar e backup
-- ============================================================
SELECT filial, faturamento
FROM (
  SELECT 0 AS ordem, 'filial' AS filial, 'faturamento' AS faturamento
  UNION ALL
  SELECT 1, f.nome, REPLACE(SUM(pi.quantidade * pi.preco_unitario), '.', ',')
  FROM pedidos p
  JOIN filiais f       ON f.id = p.filial_id
  JOIN pedido_itens pi ON pi.pedido_id = p.id
  WHERE p.status <> 'cancelado'
  GROUP BY f.nome
) AS t
ORDER BY ordem, filial
INTO OUTFILE 'C:/ProgramData/MySQL/MySQL Server 9.7/Uploads/faturamento-filiais.csv'
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ';'
LINES TERMINATED BY '\r\n';
