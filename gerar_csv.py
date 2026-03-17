"""
Script para gerar um CSV fictício com erros intencionais para exercitar o ETL Transform.
Inclui: dados duplicados, faltando, mal formatados, inconsistentes, lixo, etc.
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

NOMES = [
    "João Silva", "Maria Santos", "Pedro Oliveira", "Ana Costa", "Carlos Souza",
    "Juliana Lima", "Roberto Ferreira", "Fernanda Rocha", "Lucas Martins", "Amanda Alves",
    "Bruno Pereira", "Camila Rodrigues", "Daniel Ribeiro", "Elena Nascimento", "Felipe Carvalho",
]

CIDADES = [
    "São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Porto Alegre",
    "Brasília", "Salvador", "Fortaleza", "Recife", "Manaus", "Belém", "Goiânia",
]

DEPARTAMENTOS = [
    "Vendas", "TI", "RH", "Financeiro", "Marketing", "Operações", "Logística"
]

ERROS_CIDADE = [
    "Sao Paulo", "rio de janeiro", "BELO HORIZONTE", "curitiba", "S.Paulo", "sampa",
    "S.Paulo", "sp", "rj", "bh", "capital", "interior", "???", "N/A", "não informado",
    "Sao Paolo", "Rio", "Belém PA", "  São Paulo  ", "\tCuritiba", ""
]

ERROS_DEPTO = [
    "vendas", "TI ", " rh", " rh ", "Financeira", "mkt", "op", "LOGISTICA",
    "ti", "TI", "Rh", "VENDAS", "operacoes", "fin", "adm", "??", "N/A", ""
]

ERROS_ATIVO = [
    "Sim", "Não", "sim", "nao", "NAO", "S", "N", "s", "n", "1", "0", "true",
    "false", "TRUE", "sim ", " SIM", "  nao  ", "S/N", "x", "?", "", "y"
]

ERROS_EMAIL = [
    "semarroba", "email@semdominio", "@empresa.com.br", "email com espaços @x.com",
    "email@", "email@.", "@.com", "invalido", "teste", "  @empresa.com.br",
    "nome@.com.br", "nome@empresa", "nome sobrenome@empresa.com.br", ""
]

ERROS_NOME = ["", "   ", "123", "Maria123", "João@Silva", "A", "N/A", "???"]

LIXO = ["NULL", "null", "NA", "n/d", "undefined", "---", "...", "#N/A", "#REF!", "???", "***"]


def data_aleatoria(inicio_ano=1980, fim_ano=2005):
    inicio = datetime(inicio_ano, 1, 1)
    fim = datetime(fim_ano, 12, 31)
    delta = (fim - inicio).days
    return (inicio + timedelta(days=random.randint(0, delta))).strftime("%Y-%m-%d")


def data_invalida():
    erros = [
        "2025-13-45", "31/02/1990", "1990-02-30", "00-00-0000", "data", "2024-2-5",
        "32/01/1995", "1999/12/31", "01-12-2020", "31-12-99", "2025-01-01",
        "1800-01-01", "9999-99-99", "hoje", "ontem", "01/01/1900",
        " 2020-05-15 ", "2020-13-01", "2020-00-15", ""
    ]
    return random.choice(erros)


def gerar_telefone():
    return f"+55 11 9{random.randint(7000, 9999)}-{random.randint(1000, 9999)}"


def telefone_invalido():
    erros = [
        "11999999999", "abc", "11 9999", "55-11-99999-9999", "(11)99999-9999",
        "11 9 9999 9999", "numero", "telefone", "N/A", "00000000000",
        "+55 (11) 99999-9999", "55 11 99999 9999", "  ", ""
    ]
    return random.choice(erros)


def salario_invalido():
    erros = [
        "abc", "-100", "-5000", "1.000,50", "10.000", "R$ 5.000", "cinco mil",
        "R$5.000,00", "5000 reais", "salario", "N/A", "0", "999999999",
        "1,5", "2.500,50", " 5000 ", ""
    ]
    return random.choice(erros)


def adicionar_espacos(valor):
    """Adiciona espaços/tabs indevidos."""
    if random.random() > 0.5:
        return f"  {valor}  "
    if random.random() > 0.5:
        return f"\t{valor}"
    if random.random() > 0.5:
        return f"{valor}\n"
    return valor


def introduzir_erros(linha, colunas):
    """Introduz erros em ~45% das linhas, às vezes múltiplos por linha."""
    if random.random() > 0.45:
        return linha

    num_erros = random.randint(1, 4)  # 1 a 4 tipos de erro na mesma linha

    for _ in range(num_erros):
        tipo = random.choice([
            "vazio", "formato_errado", "inconsistente", "tipo_errado",
            "lixo", "espacos", "multi_campo"
        ])

        if tipo == "vazio":
            idxs = random.sample(range(1, len(colunas)), random.randint(1, 5))
            for i in idxs:
                linha[i] = ""

        elif tipo == "formato_errado":
            campo = random.choice(["email", "data_nascimento", "data_admissao", "telefone", "salario"])
            idx = colunas.index(campo)
            if campo == "email":
                linha[idx] = random.choice(ERROS_EMAIL)
            elif campo in ["data_nascimento", "data_admissao"]:
                linha[idx] = data_invalida()
            elif campo == "telefone":
                linha[idx] = telefone_invalido()
            elif campo == "salario":
                linha[idx] = salario_invalido()

        elif tipo == "inconsistente":
            if random.random() > 0.3:
                linha[colunas.index("ativo")] = random.choice(ERROS_ATIVO)
            if random.random() > 0.3:
                linha[colunas.index("cidade")] = random.choice(ERROS_CIDADE)
            if random.random() > 0.3:
                linha[colunas.index("departamento")] = random.choice(ERROS_DEPTO)
            if random.random() > 0.7:
                linha[colunas.index("nome")] = random.choice(ERROS_NOME)

        elif tipo == "tipo_errado":
            linha[colunas.index("salario")] = salario_invalido()

        elif tipo == "lixo":
            idx = random.randint(1, len(colunas) - 1)
            linha[idx] = random.choice(LIXO)

        elif tipo == "espacos":
            idx = random.randint(1, len(colunas) - 1)
            if linha[idx]:
                linha[idx] = adicionar_espacos(str(linha[idx]))

        elif tipo == "multi_campo":
            linha[colunas.index("cidade")] = random.choice(ERROS_CIDADE)
            linha[colunas.index("departamento")] = random.choice(ERROS_DEPTO)
            linha[colunas.index("ativo")] = random.choice(ERROS_ATIVO)

    return linha


def gerar_csv(saida="dados_ficticios.csv", num_linhas=15000):
    colunas = [
        "id", "nome", "email", "cidade", "departamento", "data_nascimento",
        "salario", "ativo", "telefone", "data_admissao", "observacao"
    ]

    linhas_geradas = []
    ids_usados = set()

    with open(saida, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(colunas)

        for i in range(1, num_linhas + 1):
            nome = random.choice(NOMES)
            base = nome.lower().replace(" ", ".").replace("ã", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
            email = f"{base}{i}@empresa.com.br"

            linha = [
                i,
                nome,
                email,
                random.choice(CIDADES),
                random.choice(DEPARTAMENTOS),
                data_aleatoria(),
                round(random.uniform(2500, 15000), 2),
                random.choice(["Sim", "Não"]),
                gerar_telefone(),
                data_aleatoria(2015, 2024),
                f"Registro {i} - observacao de exemplo"
            ]

            # 6% linhas duplicadas da anterior
            if linhas_geradas and random.random() < 0.06:
                linha_dup = [x for x in linhas_geradas[-1]]
                linha_dup[0] = i
                linha = introduzir_erros(linha_dup, colunas)
            else:
                linha = introduzir_erros(linha, colunas)

            # 2% IDs duplicados
            if random.random() < 0.02 and ids_usados:
                linha[0] = random.choice(list(ids_usados))
            else:
                ids_usados.add(linha[0])

            # 0.5% linha com colunas extras (adiciona ;extra no fim)
            if random.random() < 0.005:
                linha.append("coluna_fantasma;outro_lixo")
            # 0.5% linha incompleta (remove ultima coluna)
            elif random.random() < 0.005 and len(linha) > 1:
                linha = linha[:-1]

            linhas_geradas.append(linha)
            writer.writerow(linha)

    tamanho_mb = Path(saida).stat().st_size / (1024 * 1024)
    print(f"CSV gerado com MUITOS erros: {saida}")
    print(f"  Linhas: {num_linhas:,}")
    print(f"  Tamanho: {tamanho_mb:.2f} MB")
    print("  Erros: duplicados, vazios, formatos invalidos, lixo, espacos, colunas erradas")


if __name__ == "__main__":
    import sys
    saida = sys.argv[1] if len(sys.argv) > 1 else "dados_ficticios.csv"
    gerar_csv(saida=saida)


print("CSV gerado com sucesso")
