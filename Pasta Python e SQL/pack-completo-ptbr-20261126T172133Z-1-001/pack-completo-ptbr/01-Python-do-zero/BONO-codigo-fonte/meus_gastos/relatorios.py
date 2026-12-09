# relatorios.py — contas sobre a lista de gastos (não conversa com o usuário)


def filtrar(gastos, mes="", categoria=""):
    resultado = gastos
    if mes:
        resultado = [g for g in resultado if g.e_do_mes(mes)]
    if categoria:
        resultado = [g for g in resultado if g.categoria == categoria]
    return resultado


def total(gastos):
    return sum(g.valor for g in gastos)


def totais_por_categoria(gastos):
    totais = {}
    for g in gastos:
        totais[g.categoria] = totais.get(g.categoria, 0) + g.valor
    return totais


def barra(porcentagem, largura=20):
    cheios = round(porcentagem / 100 * largura)
    return "█" * cheios + "░" * (largura - cheios)


def resumo_mensal(gastos, mes):
    do_mes = filtrar(gastos, mes=mes)
    total_mes = total(do_mes)
    if total_mes == 0:
        return f"Nenhum gasto em {mes}."
    totais = totais_por_categoria(do_mes)
    linhas = [f"Resumo de {mes} — total R$ {total_mes:.2f}"]
    for categoria in sorted(totais, key=totais.get, reverse=True):
        porcentagem = totais[categoria] / total_mes * 100
        linhas.append(f"{categoria:<10} R$ {totais[categoria]:>10.2f}  "
                      f"{barra(porcentagem)} {porcentagem:5.1f}%")
    return "\n".join(linhas)
