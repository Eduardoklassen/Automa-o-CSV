"""
Gerador Automatico de Relatorio de Vendas

Este script le uma planilha de vendas (arquivo CSV) e gera
automaticamente um relatorio com os principais numeros:
total vendido, produto mais vendido, media por venda e
um resumo por categoria.

A ideia e simular uma tarefa que normalmente seria feita
manualmente no Excel, mas aqui e resolvida com automacao.

Autor: Eduardo Klassen
"""

import csv                      # biblioteca padrao do Python para ler arquivos CSV
from datetime import datetime   # usada para colocar a data/hora no relatorio


def ler_vendas(caminho_arquivo):
    """
    Le o arquivo CSV e devolve uma lista de vendas.
    
    """
    vendas = []

    # abrimos o arquivo em modo leitura ('r'), com acentos (utf-8)
    with open(caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)  # le cada linha ja como dicionario

        for linha in leitor:
            # convertemos os campos numericos de texto para numero
            venda = {
                "produto": linha["produto"],
                "categoria": linha["categoria"],
                "quantidade": int(linha["quantidade"]),
                "valor": float(linha["valor"]),
            }
            vendas.append(venda)

    return vendas


def calcular_totais(vendas):
    
    """
    Recebe a lista de vendas e calcula os numeros principais do relatorio.
    """
    
    total_faturado = 0.0          # soma de todo o dinheiro vendido
    total_itens = 0               # soma da quantidade de itens
    vendas_por_produto = {}       # quanto cada produto vendeu 
    vendas_por_categoria = {}     # quanto cada categoria vendeu 

    for venda in vendas:
        # o valor total daquela linha e o preco vezes a quantidade
        valor_total_linha = venda["valor"] * venda["quantidade"]

        total_faturado += valor_total_linha
        total_itens += venda["quantidade"]

        # somamos no produto correspondente
        produto = venda["produto"]
        vendas_por_produto[produto] = vendas_por_produto.get(produto, 0) + valor_total_linha

        # somamos na categoria correspondente
        categoria = venda["categoria"]
        vendas_por_categoria[categoria] = vendas_por_categoria.get(categoria, 0) + valor_total_linha

    # descobrimos qual produto vendeu mais
    produto_top = max(vendas_por_produto, key=vendas_por_produto.get)

    # media por venda: total dividido pelo numero de linhas
    media_por_venda = total_faturado / len(vendas) if vendas else 0

    return {
        "total_faturado": total_faturado,
        "total_itens": total_itens,
        "produto_top": produto_top,
        "media_por_venda": media_por_venda,
        "por_categoria": vendas_por_categoria,
    }


def gerar_arquivo_relatorio(totais, caminho_saida):
    """
    Escreve os resultados num arquivo de texto simples e legivel.
    """
    with open(caminho_saida, mode="w", encoding="utf-8") as saida:
        saida.write("=" * 40 + "\n")
        saida.write("      RELATORIO DE VENDAS\n")
        saida.write("=" * 40 + "\n")
        saida.write(f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")

        saida.write(f"Total faturado: R$ {totais['total_faturado']:.2f}\n")
        saida.write(f"Itens vendidos: {totais['total_itens']}\n")
        saida.write(f"Media por venda: R$ {totais['media_por_venda']:.2f}\n")
        saida.write(f"Produto que mais vendeu: {totais['produto_top']}\n\n")

        saida.write("Vendas por categoria:\n")
        for categoria, valor in totais["por_categoria"].items():
            saida.write(f"  - {categoria}: R$ {valor:.2f}\n")

        saida.write("\n" + "=" * 40 + "\n")


def main():
    """
    Funcao principal: junta todos os passos.
    1. le o arquivo   2. calcula   3. gera o relatorio   4. mostra na tela
    """
    arquivo_entrada = "vendas.csv"
    arquivo_saida = "relatorio.txt"

    print("Lendo o arquivo de vendas...")
    vendas = ler_vendas(arquivo_entrada)

    print("Calculando os totais...")
    totais = calcular_totais(vendas)

    print("Gerando o relatorio...")
    gerar_arquivo_relatorio(totais, arquivo_saida)

    # mostramos um resumo tambem no terminal
    print("\nRelatorio gerado com sucesso! (veja o arquivo relatorio.txt)\n")
    print(f"Total faturado: R$ {totais['total_faturado']:.2f}")
    print(f"Produto mais vendido: {totais['produto_top']}")


# esta linha garante que o main() so roda quando executamos este arquivo
if __name__ == "__main__":
    main()
