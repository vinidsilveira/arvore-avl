# =============================================================
#  Árvore AVL — Algoritmos e Programação: Árvores e Ordenação
#  Autor: [Vinicius D. da Silveira]
# =============================================================


# 
#  Nó da Árvore AVL
# 
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1


# 
#  Árvore AVL
# 
class ArvoreAVL:

    def __init__(self):
        self.raiz = None

    #  Altura e Fator de Balanceamento 

    def _altura(self, no):
        r"""Retorna a altura de um nó (0 se nulo).r"""
        return no.altura if no else 0

    def _fator_balanceamento(self, no):
        r"""FB = altura(esquerda) - altura(direita). Deve estar entre -1 e 1.r"""
        return self._altura(no.esquerda) - self._altura(no.direita) if no else 0

    def _atualizar_altura(self, no):
        r"""Recalcula a altura após rotações.r"""
        no.altura = 1 + max(self._altura(no.esquerda), self._altura(no.direita))

    #  Rotações 

    def _rotacao_direita(self, y):
        r"""
        Rotação simples à DIREITA (caso LL).

             y                x
            / \              / \
           x   T3    →     T1   y
          / \                  / \
         T1  T2              T2  T3
        r"""
        x = y.esquerda
        T2 = x.direita

        x.direita = y
        y.esquerda = T2

        self._atualizar_altura(y)
        self._atualizar_altura(x)
        return x  # nova raiz da subárvore

    def _rotacao_esquerda(self, x):
        r"""
        Rotação simples à ESQUERDA (caso RR).

           x                  y
          / \                / \
         T1   y      →      x   T3
             / \           / \
            T2  T3        T1  T2
        r"""
        y = x.direita
        T2 = y.esquerda

        y.esquerda = x
        x.direita = T2

        self._atualizar_altura(x)
        self._atualizar_altura(y)
        return y  # nova raiz da subárvore

    def _balancear(self, no):
        r"""Verifica e aplica a rotação necessária para manter o balanceamento.r"""
        self._atualizar_altura(no)
        fb = self._fator_balanceamento(no)

        # Caso LL — subárvore esquerda pesada, filho esquerdo ok ou esq-pesado
        if fb > 1 and self._fator_balanceamento(no.esquerda) >= 0:
            return self._rotacao_direita(no)

        # Caso LR — subárvore esquerda pesada, filho esquerdo dir-pesado
        if fb > 1 and self._fator_balanceamento(no.esquerda) < 0:
            no.esquerda = self._rotacao_esquerda(no.esquerda)
            return self._rotacao_direita(no)

        # Caso RR — subárvore direita pesada, filho direito ok ou dir-pesado
        if fb < -1 and self._fator_balanceamento(no.direita) <= 0:
            return self._rotacao_esquerda(no)

        # Caso RL — subárvore direita pesada, filho direito esq-pesado
        if fb < -1 and self._fator_balanceamento(no.direita) > 0:
            no.direita = self._rotacao_direita(no.direita)
            return self._rotacao_esquerda(no)

        return no  # já está balanceado

    #  Inserção 

    def inserir(self, valor):
        self.raiz = self._inserir(self.raiz, valor)

    def _inserir(self, no, valor):
        # 1. Inserção padrão de BST
        if not no:
            return No(valor)
        if valor < no.valor:
            no.esquerda = self._inserir(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._inserir(no.direita, valor)
        else:
            return no  # valores duplicados são ignorados

        # 2. Rebalancear no caminho de volta (pós-recursão)
        return self._balancear(no)

    #  Remoção 

    def remover(self, valor):
        self.raiz = self._remover(self.raiz, valor)

    def _remover(self, no, valor):
        # 1. Remoção padrão de BST
        if not no:
            return no  # elemento não encontrado

        if valor < no.valor:
            no.esquerda = self._remover(no.esquerda, valor)
        elif valor > no.valor:
            no.direita = self._remover(no.direita, valor)
        else:
            # Encontrou o nó a remover
            if not no.esquerda:
                return no.direita
            elif not no.direita:
                return no.esquerda

            # Nó com dois filhos: substitui pelo menor da subárvore direita (sucessor)
            sucessor = self._minimo(no.direita)
            no.valor = sucessor.valor
            no.direita = self._remover(no.direita, sucessor.valor)

        # 2. Rebalancear
        return self._balancear(no)

    def _minimo(self, no):
        r"""Encontra o nó com menor valor (mais à esquerda).r"""
        atual = no
        while atual.esquerda:
            atual = atual.esquerda
        return atual

    #  Busca 

    def buscar(self, valor):
        r"""
        Retorna (caminho_percorrido, encontrado).
        caminho_percorrido é uma lista de valores visitados.
        r"""
        caminho = []
        encontrado = self._buscar(self.raiz, valor, caminho)
        return caminho, encontrado

    def _buscar(self, no, valor, caminho):
        if not no:
            return False
        caminho.append(no.valor)
        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._buscar(no.esquerda, valor, caminho)
        else:
            return self._buscar(no.direita, valor, caminho)

    #  Travessias 

    def pre_ordem(self):
        r"""Raiz → Esquerda → Direitar"""
        resultado = []
        self._pre_ordem(self.raiz, resultado)
        return resultado

    def _pre_ordem(self, no, resultado):
        if no:
            resultado.append(no.valor)
            self._pre_ordem(no.esquerda, resultado)
            self._pre_ordem(no.direita, resultado)

    def em_ordem(self):
        r"""Esquerda → Raiz → Direita (produz sequência ordenada)r"""
        resultado = []
        self._em_ordem(self.raiz, resultado)
        return resultado

    def _em_ordem(self, no, resultado):
        if no:
            self._em_ordem(no.esquerda, resultado)
            resultado.append(no.valor)
            self._em_ordem(no.direita, resultado)

    def pos_ordem(self):
        r"""Esquerda → Direita → Raizr"""
        resultado = []
        self._pos_ordem(self.raiz, resultado)
        return resultado

    def _pos_ordem(self, no, resultado):
        if no:
            self._pos_ordem(no.esquerda, resultado)
            self._pos_ordem(no.direita, resultado)
            resultado.append(no.valor)

    #  Exibição da Árvore 

    def exibir(self):
        r"""Exibe a árvore de forma visual no terminal.r"""
        if not self.raiz:
            print("[árvore vazia]")
        else:
            self._exibir(self.raiz, "", False)

    def _exibir(self, no, prefixo, eh_direita):
        if no:
            conector = "└── " if not eh_direita else "┌── "
            print(prefixo + conector + str(no.valor))
            novo_prefixo = prefixo + ("    " if not eh_direita else "│   ")
            self._exibir(no.direita, novo_prefixo, True)
            self._exibir(no.esquerda, novo_prefixo, False)


# 
#  Interface de Entrada
# 

def main():
    avl = ArvoreAVL()

    print("=" * 45)
    print("  Árvore AVL — Comandos disponíveis:")
    print("  i <n>  → inserir elemento")
    print("  r <n>  → remover elemento")
    print("  b <n>  → buscar elemento")
    print("  pre    → percurso Pré-Ordem")
    print("  em     → percurso Em-Ordem")
    print("  pos    → percurso Pós-Ordem")
    print("  sair   → encerrar o programa")
    print("=" * 45)

    while True:
        try:
            entrada = input("\n> ").strip().lower()
        except EOFError:
            break

        if not entrada:
            continue

        partes = entrada.split()
        comando = partes[0]

        #  Inserção 
        if comando == "i":
            if len(partes) < 2:
                print("Uso: i <número inteiro>")
                continue
            try:
                valor = int(partes[1])
                avl.inserir(valor)
                print(f"\nÁrvore após inserção de {valor}:")
                avl.exibir()
            except ValueError:
                print("Erro: o elemento deve ser um número inteiro.")

        #  Remoção 
        elif comando == "r":
            if len(partes) < 2:
                print("Uso: r <número inteiro>")
                continue
            try:
                valor = int(partes[1])
                avl.remover(valor)
                print(f"\nÁrvore após remoção de {valor}:")
                avl.exibir()
            except ValueError:
                print("Erro: o elemento deve ser um número inteiro.")

        #  Busca 
        elif comando == "b":
            if len(partes) < 2:
                print("Uso: b <número inteiro>")
                continue
            try:
                valor = int(partes[1])
                caminho, encontrado = avl.buscar(valor)
                print(f"\nBusca pelo elemento {valor}:")
                if caminho:
                    print("  Caminho percorrido:", " → ".join(map(str, caminho)))
                else:
                    print("  Árvore vazia.")
                if encontrado:
                    print(f"  Resultado: elemento {valor} ENCONTRADO.")
                else:
                    print(f"  Resultado: elemento {valor} NÃO encontrado.")
            except ValueError:
                print("Erro: o elemento deve ser um número inteiro.")

        #  Travessias 
        elif comando == "pre":
            resultado = avl.pre_ordem()
            print("Pré-Ordem:", resultado if resultado else "[árvore vazia]")

        elif comando == "em":
            resultado = avl.em_ordem()
            print("Em-Ordem:", resultado if resultado else "[árvore vazia]")

        elif comando == "pos":
            resultado = avl.pos_ordem()
            print("Pós-Ordem:", resultado if resultado else "[árvore vazia]")

        #  Sair 
        elif comando == "sair":
            print("Encerrando. Até mais!")
            break

        else:
            print(f"Comando '{comando}' não reconhecido.")


if __name__ == "__main__":
    main()