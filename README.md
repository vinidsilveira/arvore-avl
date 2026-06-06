# Árvore AVL — Implementação em Python

Trabalho prático da disciplina de **Algoritmos e Programação: Árvores e Ordenação**,
do curso de **Análise e Desenvolvimento de Sistemas (ADS)**.

---

## Sobre o Projeto

Implementação de uma **Árvore AVL** (Adelson-Velsky e Landis) em Python puro,
sem uso de bibliotecas externas. A AVL é uma árvore binária de busca autobalanceada:
após cada inserção ou remoção, a estrutura verifica e corrige automaticamente
o balanceamento via rotações, garantindo complexidade O(log n) nas operações.

---

## Funcionalidades

- Inserção de elementos inteiros com rebalanceamento automático
- Remoção de elementos com rebalanceamento automático
- Busca com exibição do caminho percorrido
- Travessias: Pré-Ordem, Em-Ordem e Pós-Ordem
- Visualização da árvore no terminal após cada operação
- Interface via linha de comando com entrada textual

---

## Como Executar

**Pré-requisito:** Python 3.6 ou superior.

```bash
python arvore_avl.py
```

Nenhuma instalação adicional é necessária.

---

## Comandos Disponíveis

| Comando | Descrição                              | Exemplo |
| ------- | -------------------------------------- | ------- |
| `i <n>` | Insere o elemento `n` na árvore        | `i 45`  |
| `r <n>` | Remove o elemento `n` da árvore        | `r 45`  |
| `b <n>` | Busca o elemento `n` e exibe o caminho | `b 45`  |
| `pre`   | Exibe o percurso Pré-Ordem             | `pre`   |
| `em`    | Exibe o percurso Em-Ordem              | `em`    |
| `pos`   | Exibe o percurso Pós-Ordem             | `pos`   |
| `sair`  | Encerra o programa                     | `sair`  |

---

## Exemplo de Uso

```
> i 10
Árvore após inserção de 10:
└── 10

> i 20
Árvore após inserção de 20:
└── 10
    ┌── 20

> i 30
Árvore após inserção de 30:
└── 20
    ┌── 30
    └── 10

> b 30
Busca pelo elemento 30:
  Caminho percorrido: 20 → 30
  Resultado: elemento 30 ENCONTRADO.

> em
Em-Ordem: [10, 20, 30]
```

> A inserção de `10, 20, 30` (caso RR) aciona uma rotação simples à esquerda,
> reposicionando `20` como raiz. Esse é o balanceamento AVL em ação.

---

## Estrutura do Código

```
arvore_avl.py
├── class No               # Nó com valor, filhos e altura
└── class ArvoreAVL
    ├── Utilitários        # altura, fator de balanceamento, atualizar altura
    ├── Rotações           # rotacao_direita, rotacao_esquerda
    ├── _balancear         # aplica a rotação correta (LL, RR, LR, RL)
    ├── inserir / remover / buscar
    ├── pre_ordem / em_ordem / pos_ordem
    └── exibir             # visualização da árvore no terminal
```

---

## Conceitos Aplicados

**Rotações AVL**

| Caso | Situação                                | Rotação aplicada          |
| ---- | --------------------------------------- | ------------------------- |
| LL   | Inserção na subárvore esquerda-esquerda | Simples à direita         |
| RR   | Inserção na subárvore direita-direita   | Simples à esquerda        |
| LR   | Inserção na subárvore esquerda-direita  | Dupla: esquerda + direita |
| RL   | Inserção na subárvore direita-esquerda  | Dupla: direita + esquerda |

**Travessias**

- **Pré-Ordem** (Raiz → Esquerda → Direita): útil para copiar ou serializar a árvore
- **Em-Ordem** (Esquerda → Raiz → Direita): produz os elementos em ordem crescente
- **Pós-Ordem** (Esquerda → Direita → Raiz): útil para deletar ou avaliar a árvore

---

## Informações Acadêmicas

|            |                                               |
| ---------- | --------------------------------------------- |
| Curso      | Análise e Desenvolvimento de Sistemas (ADS)   |
| Disciplina | Algoritmos e Programação: Árvores e Ordenação |
| Atividade  | Desafio — Implementação de Árvore AVL         |
| Linguagem  | Python 3                                      |
