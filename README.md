# Sistema de Controle de Qualidade de Peças

## Descrição

Este projeto foi desenvolvido como parte da disciplina de Algoritmos e Lógica de Programação. O objetivo é simular um sistema simples de controle de qualidade de peças em um ambiente industrial.

O sistema permite cadastrar peças, validar seus atributos e classificá-las como aprovadas ou reprovadas com base em critérios definidos. As peças aprovadas são organizadas em caixas com capacidade limitada, simulando um processo real de armazenamento.

---

## Funcionalidades

- Cadastro de peças (ID, peso, cor e comprimento)
- Validação automática com base em regras:
  - Peso entre 95 e 105
  - Cor azul ou verde
  - Comprimento entre 10 e 20
- Classificação em:
  - Aprovadas
  - Reprovadas (com indicação dos erros)
- Organização em caixas com capacidade de até 10 peças
- Fechamento automático das caixas ao atingir o limite
- Listagem de todas as peças cadastradas
- Remoção de peças por ID
- Relatório com:
  - Total de peças aprovadas
  - Total de peças reprovadas
  - Quantidade de caixas utilizadas

---

## Como executar

1. Certifique-se de ter o Python instalado (versão 3 ou superior)
2. Baixe ou clone o repositório
3. Execute o programa:

```bash
python nome_do_arquivo.py
```

---

## Exemplo de uso

### Cadastro de peça válida

```
ID: 1
Peso: 100
Cor: azul
Comprimento: 15
```

Saída:

```
Peça aprovada
```

---

### Cadastro de peça inválida

```
ID: 2
Peso: 50
Cor: vermelho
Comprimento: 5
```

Saída:

```
Peça reprovada: ['Peso fora do padrão', 'Cor inválida', 'Comprimento fora do padrão']
```

---

## Observações

Os dados são armazenados em memória durante a execução do programa. Ao encerrar, todas as informações são resetadas.

---

## Possíveis melhorias

- Persistência de dados em arquivo ou banco de dados
- Interface gráfica
- Integração com sensores para coleta automática de dados
- Uso de inteligência artificial para análise de padrões
