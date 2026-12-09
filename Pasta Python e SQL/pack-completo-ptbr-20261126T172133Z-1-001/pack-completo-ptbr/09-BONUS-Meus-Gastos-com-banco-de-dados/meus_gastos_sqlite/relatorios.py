# relatorios.py — resumo mensal com SQL (não conversa com o usuário)
import armazem


def total(gastos):
    return sum(g.valor for g in gastos)


def totais_por_categoria(mes):
    """Lista de linhas (categoria, total) do mês, da maior para a menor."""
    return armazem.consultar(
        """SELECT categoria, SUM(valor)
           FROM gastos
           WHERE data LIKE ? || '%'
           GROUP BY categoria
           ORDER BY 2 DESC""",
        (mes,))


def barra(porcentagem, largura=20):
    cheios = round(porcentagem / 100 * largura)
    return "█" * cheios + "░" * (largura - cheios)


def resumo_mensal(mes):
    totais = totais_por_categoria(mes)
    if not totais:
        return f"Nenhum gasto em {mes}."
    total_mes = sum(subtotal for categoria, subtotal in totais)
    linhas = [f"Resumo de {mes} — total R$ {total_mes:.2f}"]
    for categoria, subtotal in totais:
        porcentagem = subtotal / total_mes * 100
        linhas.append(f"{categoria:<10} R$ {subtotal:>10.2f}  "
                      f"{barra(porcentagem)} {porcentagem:5.1f}%")
    return "\n".join(linhas)
