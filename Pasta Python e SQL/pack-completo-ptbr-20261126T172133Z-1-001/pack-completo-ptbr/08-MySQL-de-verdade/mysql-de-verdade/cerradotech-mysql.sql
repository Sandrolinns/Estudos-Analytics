-- ============================================================
--  CerradoTech para MySQL — banco de dados didático
--  Guia «MySQL de verdade» · Loja do Estudante
--  Motor: MySQL 9.7 LTS (também funciona no 8.4 e no 8.0).
--  É o mesmo banco do caderno de prática de SQL, com tipos do
--  MySQL: datas DATE, preços DECIMAL, BOOLEAN e motor InnoDB.
--
--  Como carregar:
--    Workbench: File > Open SQL Script, escolha este arquivo e
--    execute tudo com o raio.
--    Console:   entre com  mysql -u root -p  e digite
--               SOURCE C:/caminho/para/cerradotech-mysql.sql;
--               (no PowerShell o operador < não funciona; no cmd sim:
--               mysql -u root -p < cerradotech-mysql.sql)
--    XAMPP / MariaDB 10.4: apague «COLLATE utf8mb4_0900_ai_ci» da
--               linha CREATE DATABASE (o MariaDB não conhece essa collation).
-- ============================================================

-- Se o banco já existe, ele é apagado e criado de novo, vazio.
DROP DATABASE IF EXISTS cerradotech;
CREATE DATABASE cerradotech CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE cerradotech;

-- ------------------------------------------------------------
--  1. CATEGORIAS — seções do catálogo
-- ------------------------------------------------------------
CREATE TABLE categorias (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    nome  VARCHAR(40) NOT NULL UNIQUE
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  2. PRODUTOS — catálogo com preço ATUAL e estoque
--     ativo = FALSE significa que o produto não é mais vendido
--     (mas pode ter vendas históricas em pedido_itens).
-- ------------------------------------------------------------
CREATE TABLE produtos (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    nome          VARCHAR(80)   NOT NULL,
    categoria_id  INT           NOT NULL,
    preco         DECIMAL(12,2) NOT NULL CHECK (preco > 0),
    estoque       INT           NOT NULL DEFAULT 0 CHECK (estoque >= 0),
    ativo         BOOLEAN       NOT NULL DEFAULT TRUE,
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  3. FILIAIS — lojas físicas da rede
--     estado = sigla da UF (SP, MG, PR, RS, GO).
-- ------------------------------------------------------------
CREATE TABLE filiais (
    id      INT AUTO_INCREMENT PRIMARY KEY,
    nome    VARCHAR(60) NOT NULL UNIQUE,
    cidade  VARCHAR(60) NOT NULL,
    estado  CHAR(2)     NOT NULL
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  4. FUNCIONARIOS — chefe_id aponta para outro funcionário (self-join).
--     Os gerentes não têm chefe (chefe_id NULL).
-- ------------------------------------------------------------
CREATE TABLE funcionarios (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    nome           VARCHAR(40)   NOT NULL,
    sobrenome      VARCHAR(40)   NOT NULL,
    filial_id      INT           NOT NULL,
    cargo          ENUM('vendedor', 'supervisor', 'gerente') NOT NULL,
    salario        DECIMAL(12,2) NOT NULL CHECK (salario > 0),
    data_admissao  DATE          NOT NULL,
    chefe_id       INT NULL,
    FOREIGN KEY (filial_id) REFERENCES filiais(id),
    FOREIGN KEY (chefe_id)  REFERENCES funcionarios(id) ON DELETE SET NULL
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  5. CLIENTES — identificados pelo CPF (11 dígitos, só números);
--     o email pode faltar. estado = UF.
-- ------------------------------------------------------------
CREATE TABLE clientes (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    nome           VARCHAR(40)  NOT NULL,
    sobrenome      VARCHAR(40)  NOT NULL,
    cpf            CHAR(11)     NOT NULL UNIQUE CHECK (CHAR_LENGTH(cpf) = 11),
    email          VARCHAR(100) UNIQUE,
    estado         CHAR(2)      NOT NULL,
    data_cadastro  DATE         NOT NULL
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  6. PEDIDOS — cabeçalho da venda.
--     canal = 'site' -> funcionario_id é NULL (ninguém atendeu).
--     canal = 'loja' -> funcionario_id é o vendedor.
--     Os pedidos 'cancelado' NÃO devem entrar no faturamento.
-- ------------------------------------------------------------
CREATE TABLE pedidos (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id      INT  NOT NULL,
    funcionario_id  INT  NULL,
    filial_id       INT  NOT NULL,
    data            DATE NOT NULL,
    status          ENUM('pendente', 'pago', 'enviado', 'cancelado') NOT NULL DEFAULT 'pendente',
    canal           ENUM('loja', 'site') NOT NULL,
    FOREIGN KEY (cliente_id)     REFERENCES clientes(id),
    FOREIGN KEY (funcionario_id) REFERENCES funcionarios(id),
    FOREIGN KEY (filial_id)      REFERENCES filiais(id)
) ENGINE = InnoDB;

-- ------------------------------------------------------------
--  7. PEDIDO_ITENS — linhas (itens) de cada pedido.
--     preco_unitario é COPIADO do preço do produto no
--     momento da venda: se depois o produto ficar mais caro,
--     o pedido antigo continua valendo o que foi pago.
-- ------------------------------------------------------------
CREATE TABLE pedido_itens (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    pedido_id       INT           NOT NULL,
    produto_id      INT           NOT NULL,
    quantidade      INT           NOT NULL CHECK (quantidade > 0),
    preco_unitario  DECIMAL(12,2) NOT NULL CHECK (preco_unitario > 0),
    FOREIGN KEY (pedido_id)  REFERENCES pedidos(id) ON DELETE CASCADE,
    FOREIGN KEY (produto_id) REFERENCES produtos(id)
) ENGINE = InnoDB;

-- ============================================================
--  DADOS
-- ============================================================

-- ---------- categorias (8) ----------
INSERT INTO categorias (id, nome) VALUES
    (1, 'Notebooks'),
    (2, 'Monitores'),
    (3, 'Periféricos'),
    (4, 'Armazenamento'),
    (5, 'Componentes'),
    (6, 'Redes'),
    (7, 'Áudio'),
    (8, 'Acessórios');

-- ---------- produtos (25) ----------
-- De propósito:
--   * Nunca vendidos: 20 (Fonte Corsair, inativo), 22 (Switch TP-Link), 25 (Mochila Samsonite).
--   * Inativos: 6 (Galaxy Book2), 20 (Fonte Corsair), 24 (JBL Go 3).
--   * Categorias com mais de 3 produtos ativos: Notebooks (5) e Periféricos (5).
--   * Preços que mudaram durante 2025 (ver pedido_itens): 1, 7, 11, 13, 15.
INSERT INTO produtos (id, nome, categoria_id, preco, estoque, ativo) VALUES
    ( 1, 'Notebook Lenovo IdeaPad 3 15" Ryzen 5', 1, 4599, 12, 1),
    ( 2, 'Notebook HP 15 Intel Core i5',          1, 5299,  8, 1),
    ( 3, 'Notebook ASUS Vivobook 14 Core i3',     1, 3599, 15, 1),
    ( 4, 'Notebook Dell Inspiron 15 Core i7',     1, 7899,  5, 1),
    ( 5, 'Notebook Acer Aspire 5 Ryzen 7',        1, 6599,  6, 1),
    ( 6, 'Notebook Samsung Galaxy Book2',         1, 5799,  0, 0),
    ( 7, 'Monitor Samsung 24" FHD',               2, 1149, 20, 1),
    ( 8, 'Monitor LG 27" IPS QHD',                2, 2099,  9, 1),
    ( 9, 'Monitor Philips 22" FHD',               2,  849, 14, 1),
    (10, 'Teclado Logitech K120',                 3,  109, 40, 1),
    (11, 'Mouse Logitech M170',                   3,   89, 55, 1),
    (12, 'Teclado mecânico Redragon Kumara',      3,  299, 18, 1),
    (13, 'Mouse gamer Logitech G203',             3,  189, 25, 1),
    (14, 'Webcam Logitech C920',                  3,  459, 10, 1),
    (15, 'SSD Kingston NV2 1 TB',                 4,  379, 30, 1),
    (16, 'HD externo Seagate 2 TB',               4,  539, 12, 1),
    (17, 'Pen drive SanDisk 64 GB',               4,   54, 80, 1),
    (18, 'Memória RAM Kingston Fury 16 GB DDR4',  5,  269, 22, 1),
    (19, 'Placa de vídeo ASUS RTX 4060',          5, 2799,  4, 1),
    (20, 'Fonte Corsair 650W',                    5,  579,  0, 0),
    (21, 'Roteador TP-Link Archer C6',            6,  249, 16, 1),
    (22, 'Switch TP-Link 8 portas',               6,  149,  9, 1),
    (23, 'Fone de ouvido JBL Tune 510BT',         7,  309, 24, 1),
    (24, 'Caixa de som Bluetooth JBL Go 3',       7,  339,  0, 0),
    (25, 'Mochila para notebook Samsonite',       8,  369, 11, 1);

-- ---------- filiais (5) ----------
INSERT INTO filiais (id, nome, cidade, estado) VALUES
    (1, 'CerradoTech Paulista',     'São Paulo',      'SP'),
    (2, 'CerradoTech Savassi',      'Belo Horizonte', 'MG'),
    (3, 'CerradoTech Curitiba',     'Curitiba',       'PR'),
    (4, 'CerradoTech Porto Alegre', 'Porto Alegre',   'RS'),
    (5, 'CerradoTech Goiânia',      'Goiânia',        'GO');

-- ---------- funcionarios (12) ----------
-- De propósito:
--   * Gerentes sem chefe: 1 (Marcelo Gonçalves) e 2 (Laura Fernandes).
--   * Supervisores respondem a um gerente; vendedores, ao seu supervisor.
--   * A filial 5 (Goiânia) tem um único funcionário (7, supervisor).
--   * Os gerentes (1 e 2) não aparecem em nenhum pedido.
INSERT INTO funcionarios (id, nome, sobrenome, filial_id, cargo, salario, data_admissao, chefe_id) VALUES
    ( 1, 'Marcelo',   'Gonçalves', 1, 'gerente',    9600, '2015-03-02', NULL),
    ( 2, 'Laura',     'Fernandes', 2, 'gerente',    9000, '2016-08-15', NULL),
    ( 3, 'Carlos',    'Rodrigues', 1, 'supervisor', 6000, '2018-05-07', 1),
    ( 4, 'Ana',       'Lopes',     2, 'supervisor', 5800, '2019-02-11', 2),
    ( 5, 'Diego',     'Martins',   3, 'supervisor', 5900, '2017-10-23', 1),
    ( 6, 'Juliana',   'Silva',     4, 'supervisor', 5700, '2020-06-01', 2),
    ( 7, 'Fábio',     'Ribeiro',   5, 'supervisor', 5600, '2021-03-15', 2),
    ( 8, 'Sofia',     'Dias',      1, 'vendedor',   3800, '2022-04-04', 3),
    ( 9, 'Thiago',    'Ramos',     1, 'vendedor',   3700, '2023-09-18', 3),
    (10, 'Valentina', 'Santana',   2, 'vendedor',   3600, '2024-02-05', 4),
    (11, 'Lucas',     'Teixeira',  3, 'vendedor',   3500, '2025-01-20', 5),
    (12, 'Camila',    'Rocha',     4, 'vendedor',   3450, '2024-11-11', 6);

-- ---------- clientes (20) ----------
-- De propósito:
--   * Sem email (NULL): 4 (Lúcia Moreira), 11 (Rafael Soares), 17 (Felipe Lima).
--   * Sem nenhum pedido: 5 (Tomás Ferreira), 12 (Paula Gomes),
--     16 (Raquel Bezerra), 20 (Mirela Santos).
--   * Com 3 ou mais pedidos não cancelados: 1 (João Silva), 2 (Maria Araújo), 3 (Pedro Álvares).
--   * Estados sem filial: BA (12), PE (18), RJ (1, 6, 13), SC (16).
--   * CPF fictício (11 dígitos, só números, dígitos verificadores válidos).
INSERT INTO clientes (id, nome, sobrenome, cpf, email, estado, data_cadastro) VALUES
    ( 1, 'João',     'Silva',     '30123456711', 'joao.silva@gmail.com',        'RJ', '2022-03-14'),
    ( 2, 'Maria',    'Araújo',    '28987654818', 'maraujo@hotmail.com',         'SP', '2022-05-02'),
    ( 3, 'Pedro',    'Álvares',   '33456789696', 'palvares@gmail.com',          'MG', '2022-08-21'),
    ( 4, 'Lúcia',    'Moreira',   '35678901907', NULL,                          'PR', '2022-11-09'),
    ( 5, 'Tomás',    'Ferreira',  '40111222036', 'tferreira@gmail.com',         'RS', '2023-01-17'),
    ( 6, 'Fernanda', 'Castro',    '31222333716', 'fcastro@yahoo.com',           'RJ', '2023-02-28'),
    ( 7, 'Matheus',  'Magalhães', '37333444139', 'matheus.magalhaes@gmail.com', 'GO', '2023-04-12'),
    ( 8, 'Amanda',   'Freitas',   '29444555674', 'afreitas@outlook.com',        'MG', '2023-06-30'),
    ( 9, 'Gabriel',  'Costa',     '38555666902', 'gcosta@gmail.com',            'PR', '2023-08-08'),
    (10, 'Carolina', 'Mendes',    '32666777812', 'cmendes@gmail.com',           'SP', '2023-10-19'),
    (11, 'Rafael',   'Soares',    '36777888039', NULL,                          'RS', '2023-12-01'),
    (12, 'Paula',    'Gomes',     '41888999560', 'pgomes@gmail.com',            'BA', '2024-01-23'),
    (13, 'Gustavo',  'Vieira',    '27999000701', 'gvieira@hotmail.com',         'RJ', '2024-03-05'),
    (14, 'Mariana',  'Oliveira',  '39000111684', 'moliveira@gmail.com',         'MG', '2024-05-16'),
    (15, 'Eduardo',  'Nunes',     '34111223150', 'enunes@gmail.com',            'GO', '2024-07-27'),
    (16, 'Raquel',   'Bezerra',   '42222334985', 'rbezerra@gmail.com',          'SC', '2024-09-10'),
    (17, 'Felipe',   'Lima',      '26333445932', NULL,                          'PR', '2024-11-22'),
    (18, 'Júlia',    'Cardoso',   '43444556497', 'jcardoso@gmail.com',          'PE', '2025-01-14'),
    (19, 'Igor',     'Barbosa',   '31555667015', 'ibarbosa@gmail.com',          'RS', '2025-03-03'),
    (20, 'Mirela',   'Santos',    '44666778837', 'msantos@gmail.com',           'SP', '2025-05-20');

-- ---------- pedidos (40, todos de 2025, 3 ou 4 por mês) ----------
-- De propósito:
--   * Cancelados (6): 5, 9, 16, 23, 30, 36.
--   * Site (12, funcionario_id NULL): 3, 6, 10, 13, 19, 21, 24, 26, 30, 34, 38, 40.
--   * Pendentes (2): 39, 40.  Pagos (5): 31, 33, 34, 35, 37.  Enviados: o resto (27).
--   * Nos pedidos de loja, filial_id = filial do funcionário.
INSERT INTO pedidos (id, cliente_id, funcionario_id, filial_id, data, status, canal) VALUES
    -- janeiro
    ( 1,  1,    8, 1, '2025-01-08', 'enviado',   'loja'),
    ( 2,  3,   10, 2, '2025-01-15', 'enviado',   'loja'),
    ( 3,  2, NULL, 1, '2025-01-27', 'enviado',   'site'),
    -- fevereiro
    ( 4,  7,    7, 5, '2025-02-04', 'enviado',   'loja'),
    ( 5,  9,   11, 3, '2025-02-12', 'cancelado', 'loja'),
    ( 6,  4, NULL, 3, '2025-02-25', 'enviado',   'site'),
    -- março
    ( 7,  2,    9, 1, '2025-03-03', 'enviado',   'loja'),
    ( 8, 13,    8, 1, '2025-03-14', 'enviado',   'loja'),
    ( 9, 11,   12, 4, '2025-03-21', 'cancelado', 'loja'),
    (10,  8, NULL, 2, '2025-03-29', 'enviado',   'site'),
    -- abril
    (11,  6,    8, 1, '2025-04-07', 'enviado',   'loja'),
    (12, 14,   10, 2, '2025-04-18', 'enviado',   'loja'),
    (13,  1, NULL, 1, '2025-04-25', 'enviado',   'site'),
    -- maio
    (14, 10,    9, 1, '2025-05-05', 'enviado',   'loja'),
    (15, 15,    7, 5, '2025-05-13', 'enviado',   'loja'),
    (16,  2,    3, 1, '2025-05-22', 'cancelado', 'loja'),
    (17, 17,   11, 3, '2025-05-30', 'enviado',   'loja'),
    -- junho
    (18, 19,   12, 4, '2025-06-06', 'enviado',   'loja'),
    (19,  3, NULL, 2, '2025-06-17', 'enviado',   'site'),
    (20,  9,   11, 3, '2025-06-26', 'enviado',   'loja'),
    -- julho
    (21,  2, NULL, 1, '2025-07-02', 'enviado',   'site'),
    (22, 18,    8, 1, '2025-07-11', 'enviado',   'loja'),
    (23,  7,    7, 5, '2025-07-24', 'cancelado', 'loja'),
    (24, 13, NULL, 1, '2025-07-30', 'enviado',   'site'),
    -- agosto
    (25,  1,    9, 1, '2025-08-05', 'enviado',   'loja'),
    (26,  6, NULL, 1, '2025-08-14', 'enviado',   'site'),
    (27, 14,    4, 2, '2025-08-27', 'enviado',   'loja'),
    -- setembro
    (28,  4,   11, 3, '2025-09-03', 'enviado',   'loja'),
    (29, 11,   12, 4, '2025-09-16', 'enviado',   'loja'),
    (30, 10, NULL, 1, '2025-09-25', 'cancelado', 'site'),
    -- outubro
    (31,  2,    8, 1, '2025-10-06', 'pago',      'loja'),
    (32,  8,   10, 2, '2025-10-15', 'enviado',   'loja'),
    (33, 19,    6, 4, '2025-10-28', 'pago',      'loja'),
    -- novembro
    (34, 15, NULL, 1, '2025-11-04', 'pago',      'site'),
    (35,  3,   10, 2, '2025-11-13', 'pago',      'loja'),
    (36, 17,    5, 3, '2025-11-21', 'cancelado', 'loja'),
    (37,  1,    9, 1, '2025-11-28', 'pago',      'loja'),
    -- dezembro
    (38, 18, NULL, 1, '2025-12-03', 'enviado',   'site'),
    (39,  2,    8, 1, '2025-12-12', 'pendente',  'loja'),
    (40,  9, NULL, 3, '2025-12-19', 'pendente',  'site');

-- ---------- pedido_itens (92) ----------
-- preco_unitario = preço do produto NA DATA do pedido.
-- Aumentos durante 2025 (por isso há itens com preço diferente do atual):
--   produto  1: R$ 4.199 até maio   -> R$ 4.599 atual
--   produto  7: R$ 1.049 até março  -> R$ 1.149 atual
--   produto 11: R$    79 até abril  -> R$    89 atual
--   produto 13: R$   169 até junho  -> R$   189 atual
--   produto 15: R$   329 até junho  -> R$   379 atual
INSERT INTO pedido_itens (id, pedido_id, produto_id, quantidade, preco_unitario) VALUES
    -- pedido 1 (João Silva, janeiro)
    ( 1,  1,  1, 1, 4199),
    ( 2,  1, 11, 1,   79),
    ( 3,  1, 10, 1,  109),
    -- pedido 2 (Pedro Álvares, janeiro)
    ( 4,  2,  7, 1, 1049),
    ( 5,  2, 17, 2,   54),
    -- pedido 3 (Maria Araújo, janeiro, site)
    ( 6,  3, 15, 1,  329),
    ( 7,  3, 18, 2,  269),
    -- pedido 4 (Matheus Magalhães, fevereiro)
    ( 8,  4,  3, 1, 3599),
    ( 9,  4, 11, 1,   79),
    -- pedido 5 (Gabriel Costa, fevereiro, CANCELADO)
    (10,  5,  8, 1, 2099),
    (11,  5, 12, 1,  299),
    -- pedido 6 (Lúcia Moreira, fevereiro, site)
    (12,  6, 23, 1,  309),
    (13,  6, 17, 3,   54),
    (14,  6, 11, 1,   79),
    -- pedido 7 (Maria Araújo, março)
    (15,  7,  2, 1, 5299),
    (16,  7,  7, 1, 1049),
    (17,  7, 10, 1,  109),
    -- pedido 8 (Gustavo Vieira, março)
    (18,  8,  9, 2,  849),
    (19,  8, 13, 1,  169),
    -- pedido 9 (Rafael Soares, março, CANCELADO)
    (20,  9,  4, 1, 7899),
    -- pedido 10 (Amanda Freitas, março, site)
    (21, 10, 16, 1,  539),
    (22, 10, 17, 1,   54),
    -- pedido 11 (Fernanda Castro, abril)
    (23, 11,  6, 1, 5799),
    (24, 11, 14, 1,  459),
    -- pedido 12 (Mariana Oliveira, abril)
    (25, 12, 19, 1, 2799),
    (26, 12, 18, 2,  269),
    -- pedido 13 (João Silva, abril, site)
    (27, 13, 21, 1,  249),
    (28, 13, 15, 1,  329),
    (29, 13, 11, 2,   79),
    -- pedido 14 (Carolina Mendes, maio)
    (30, 14,  5, 1, 6599),
    (31, 14,  7, 1, 1149),
    -- pedido 15 (Eduardo Nunes, maio)
    (32, 15, 24, 2,  339),
    (33, 15, 23, 1,  309),
    -- pedido 16 (Maria Araújo, maio, CANCELADO)
    (34, 16,  8, 1, 2099),
    -- pedido 17 (Felipe Lima, maio)
    (35, 17,  1, 1, 4199),
    (36, 17, 13, 1,  169),
    (37, 17, 10, 1,  109),
    -- pedido 18 (Igor Barbosa, junho)
    (38, 18,  9, 1,  849),
    (39, 18, 12, 1,  299),
    -- pedido 19 (Pedro Álvares, junho, site)
    (40, 19, 15, 2,  329),
    (41, 19, 17, 4,   54),
    -- pedido 20 (Gabriel Costa, junho)
    (42, 20,  6, 1, 5799),
    (43, 20, 11, 1,   89),
    -- pedido 21 (Maria Araújo, julho, site)
    (44, 21, 13, 1,  189),
    (45, 21, 12, 1,  299),
    (46, 21, 23, 1,  309),
    -- pedido 22 (Júlia Cardoso, julho)
    (47, 22,  3, 1, 3599),
    (48, 22,  7, 1, 1149),
    (49, 22, 10, 2,  109),
    -- pedido 23 (Matheus Magalhães, julho, CANCELADO)
    (50, 23,  2, 1, 5299),
    (51, 23, 15, 1,  379),
    -- pedido 24 (Gustavo Vieira, julho, site)
    (52, 24, 16, 1,  539),
    (53, 24, 21, 1,  249),
    -- pedido 25 (João Silva, agosto)
    (54, 25,  8, 1, 2099),
    (55, 25, 14, 1,  459),
    -- pedido 26 (Fernanda Castro, agosto, site)
    (56, 26, 17, 5,   54),
    (57, 26, 11, 2,   89),
    -- pedido 27 (Mariana Oliveira, agosto)
    (58, 27,  1, 1, 4599),
    (59, 27, 10, 1,  109),
    (60, 27, 11, 1,   89),
    -- pedido 28 (Lúcia Moreira, setembro)
    (61, 28,  5, 1, 6599),
    (62, 28, 15, 1,  379),
    -- pedido 29 (Rafael Soares, setembro)
    (63, 29,  7, 2, 1149),
    (64, 29, 14, 1,  459),
    -- pedido 30 (Carolina Mendes, setembro, site, CANCELADO)
    (65, 30,  4, 1, 7899),
    (66, 30, 18, 2,  269),
    -- pedido 31 (Maria Araújo, outubro)
    (67, 31,  4, 1, 7899),
    (68, 31,  8, 1, 2099),
    (69, 31, 12, 1,  299),
    -- pedido 32 (Amanda Freitas, outubro)
    (70, 32,  2, 1, 5299),
    (71, 32, 16, 1,  539),
    -- pedido 33 (Igor Barbosa, outubro)
    (72, 33, 23, 2,  309),
    (73, 33, 21, 1,  249),
    -- pedido 34 (Eduardo Nunes, novembro, site)
    (74, 34, 15, 1,  379),
    (75, 34, 18, 1,  269),
    (76, 34, 17, 2,   54),
    -- pedido 35 (Pedro Álvares, novembro)
    (77, 35,  1, 1, 4599),
    (78, 35, 13, 1,  189),
    (79, 35, 14, 1,  459),
    -- pedido 36 (Felipe Lima, novembro, CANCELADO)
    (80, 36,  3, 1, 3599),
    (81, 36, 10, 1,  109),
    -- pedido 37 (João Silva, novembro)
    (82, 37,  3, 1, 3599),
    (83, 37, 11, 1,   89),
    (84, 37, 23, 1,  309),
    -- pedido 38 (Júlia Cardoso, dezembro, site)
    (85, 38,  8, 1, 2099),
    (86, 38, 18, 2,  269),
    -- pedido 39 (Maria Araújo, dezembro, PENDENTE)
    (87, 39,  5, 1, 6599),
    (88, 39, 12, 1,  299),
    (89, 39, 13, 1,  189),
    -- pedido 40 (Gabriel Costa, dezembro, site, PENDENTE)
    (90, 40, 16, 1,  539),
    (91, 40, 21, 1,  249),
    (92, 40, 10, 1,  109);

-- Fim do script. Verificação rápida:
-- SELECT (SELECT COUNT(*) FROM categorias)   AS categorias,
--        (SELECT COUNT(*) FROM produtos)     AS produtos,
--        (SELECT COUNT(*) FROM filiais)      AS filiais,
--        (SELECT COUNT(*) FROM funcionarios) AS funcionarios,
--        (SELECT COUNT(*) FROM clientes)     AS clientes,
--        (SELECT COUNT(*) FROM pedidos)      AS pedidos,
--        (SELECT COUNT(*) FROM pedido_itens) AS pedido_itens;
