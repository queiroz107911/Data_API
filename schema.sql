CREATE TABLE IF NOT EXISTS FUNCIONARIOS (
    id              INTEGER PRIMARY KEY,
    nome            VARCHAR(100) NOT NULL,
    email           VARCHAR(100) NOT NULL UNIQUE,
    cidade          VARCHAR(100),
    departamento    VARCHAR(100),
    data_nascimento DATE,
    salario         NUMERIC(10, 2),
    ativo           VARCHAR(3),
    telefone        VARCHAR(20)
);