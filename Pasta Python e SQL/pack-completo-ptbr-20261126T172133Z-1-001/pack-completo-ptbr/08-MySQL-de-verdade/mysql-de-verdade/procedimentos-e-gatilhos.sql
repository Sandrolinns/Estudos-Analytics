-- ============================================================
--  Procedimentos, função e gatilhos (triggers) — capítulos 4 e 5
--  Guia «MySQL de verdade» · Loja do Estudante
--  Para MySQL 9.7 (também 8.4 e 8.0), sobre o banco cerradotech
--  recém-carregado.
--
--  Antes: carregue cerradotech-mysql.sql.
--  Como executar:
--    Workbench: File > Open SQL Script, escolha este arquivo e
--               execute tudo com o raio.
--    Console:   mysql -u root -p cerradotech < procedimentos-e-gatilhos.sql
--
--  Pode ser executado várias vezes: cada objeto é apagado com
--  DROP ... IF EXISTS antes de ser criado. A tabela historico_precos
--  NÃO é apagada (só é criada se não existir) para não perder o histórico.
--  As soluções dos exercícios estão em solucoes.sql.
-- ============================================================

USE cerradotech;

-- Os ; de dentro de cada rotina não cortam: a instrução termina em $$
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
--  CAPÍTULO 5 — GATILHOS (TRIGGERS)
-- ============================================================

-- ------------------------------------------------------------
--  historico_precos: um registro para cada mudança de preço.
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS historico_precos (
  id              INT AUTO_INCREMENT PRIMARY KEY,
  produto_id      INT           NOT NULL,
  preco_anterior  DECIMAL(12,2) NOT NULL,
  preco_novo      DECIMAL(12,2) NOT NULL,
  alterado_por    VARCHAR(100)  NOT NULL,
  alterado_em     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (produto_id) REFERENCES produtos(id)
) ENGINE = InnoDB;

DELIMITER $$

-- ------------------------------------------------------------
--  produtos_au_historico (After Update): se o preço mudou,
--  anota o preço anterior, o novo e quem mudou. Um UPDATE que
--  só mexe no estoque não deixa rastro.
-- ------------------------------------------------------------
DROP TRIGGER IF EXISTS produtos_au_historico$$
CREATE TRIGGER produtos_au_historico
AFTER UPDATE ON produtos
FOR EACH ROW
BEGIN
  IF NEW.preco <> OLD.preco THEN
    INSERT INTO historico_precos
      (produto_id, preco_anterior, preco_novo, alterado_por)
    VALUES (NEW.id, OLD.preco, NEW.preco, CURRENT_USER());
  END IF;
END$$

-- ------------------------------------------------------------
--  pedido_itens_bi_controle (Before Insert): não deixa lançar um
--  item de um produto inativo nem pedir mais unidades do que as
--  que existem. O erro sai como 1644 (SQLSTATE 45000) com uma
--  mensagem em português. registrar_pedido captura o erro, faz
--  ROLLBACK e o devolve do jeito que veio.
-- ------------------------------------------------------------
DROP TRIGGER IF EXISTS pedido_itens_bi_controle$$
CREATE TRIGGER pedido_itens_bi_controle
BEFORE INSERT ON pedido_itens
FOR EACH ROW
BEGIN
  DECLARE v_ativo   BOOLEAN;
  DECLARE v_estoque INT;
  DECLARE v_nome    VARCHAR(80);
  DECLARE v_msg     VARCHAR(128);   -- MESSAGE_TEXT aceita até 128 caracteres

  SELECT ativo, estoque, nome INTO v_ativo, v_estoque, v_nome
  FROM produtos WHERE id = NEW.produto_id;

  IF NOT v_ativo THEN
    SIGNAL SQLSTATE '45000'
      SET MESSAGE_TEXT = 'Não é possível vender um produto inativo';
  ELSEIF v_estoque < NEW.quantidade THEN
    SET v_msg = CONCAT('Estoque insuficiente de ', v_nome,
                       ': há ', v_estoque, ', você pediu ', NEW.quantidade);
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = v_msg;
  END IF;
END$$

DELIMITER ;

-- ------------------------------------------------------------
--  Controle: o que ficou criado
-- ------------------------------------------------------------
SELECT routine_name AS nome, routine_type AS tipo
FROM information_schema.routines
WHERE routine_schema = 'cerradotech'
ORDER BY routine_type, routine_name;

SELECT trigger_name AS nome, action_timing AS quando,
       event_manipulation AS evento, event_object_table AS tabela
FROM information_schema.triggers
WHERE trigger_schema = 'cerradotech'
ORDER BY event_object_table, action_timing;
