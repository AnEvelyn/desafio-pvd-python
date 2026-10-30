## Ponto de Venda (PDV) com Descontos em Python

O Desafio PDV em Python é um mini sistema em linha de comando (CLI) desenvolvido para o gerenciamento de descontos de um ponto de venda.

> **Primeiro Desafio Prático - Trilhas Inova Backend**  
> Este é o primeiro desafio prático desenvolvido durante a formação de Backend do programa **Trilhas Inova**, com o objetivo de fixar conceitos como lógica de programação,estruturas condicionais, laços de repetição, listas, dicionários e validação de dados em Python.

## Regras
O sistema recebe o valor da compra, em reais, e a idade do cliente. Os descontos são aplicados na seguinte ordem:

- **1. Desconto por idade:** Clientes com 65 anos ou mais recebem 20% de desconto.
- **2. Desconto adicional por valor:** Se o valor da compra, após o desconto por idade, for maior que R$ 100,00, aplica-se mais 10% de desconto sobre esse valor já reduzido.
- **3. Valor final:** O programa exibe o valor da compra após os descontos, formatado com duas casas decimais.

## Exemplo

Para uma compra de R$ 200,00 realizada por um cliente de 65 anos ou mais:

- Valor original: R$ 200,00
- Após 20% de desconto por idade: R$ 160,00
- Após 10% de desconto adicional: R$ 144,00
- Valor final: R$ 144,00

## Como executar

Instale o Python 3, caso ainda não esteja instalado.

Abra o terminal na pasta do projeto.

Execute o comando abaixo:

python3 main.py

Informe a idade e o valor da compra conforme solicitado pelo programa.

Para encerrar as compras, informe 0 no campo do valor da compra.
