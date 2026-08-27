# Gerador Automático de Relatório de Vendas

Automação simples em **Python** que lê uma planilha de vendas (CSV) e gera
automaticamente um relatório com os principais indicadores — substituindo o
trabalho manual que normalmente seria feito no Excel.

Projeto criado para estudo e prática de **automação de processos** e
manipulação de dados.

## O que ele faz

A partir de um arquivo `vendas.csv`, o script calcula e gera um relatório com:

- Total faturado (R$)
- Quantidade total de itens vendidos
- Valor médio por venda
- Produto que mais vendeu
- Resumo de vendas por categoria

O resultado é salvo em `relatorio.txt` e também exibido no terminal.

##  Tecnologias

- Python 3
- Biblioteca padrão `csv` (leitura da planilha)
- Biblioteca padrão `datetime` (data/hora no relatório)

Sem dependências externas — roda só com Python instalado.

## Como executar

```bash
# 1. clone o repositório
git clone https://github.com/Eduardoklassen/Automa-o-CSV.git

# 2. entre na pasta
cd relatorio-automatico

# 3. execute
python gerar_relatorio.py
```

O relatório será gerado no arquivo `relatorio.txt`.

## Estrutura

```
relatorio-automatico/
├── gerar_relatorio.py   # script principal (comentado)
├── vendas.csv           # planilha de exemplo
├── relatorio.txt        # relatório gerado (saída)
└── README.md
```

##  Próximos passos 

- Ler arquivos Excel (.xlsx) além de CSV
- Gerar o relatório em PDF
- Criar gráficos com os dados
- Enviar o relatório por e-mail automaticamente

---

Feito por **Eduardo Klassen** — estudante de Ciência da Computação, praticando automação
