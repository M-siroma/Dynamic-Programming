from anaconda_project.internal.conda_api import result


class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        """VERIFICA SE A PILHA ESTA VAZIA"""

        return len(self.items) == 0

    def push(self, item):
        """ADICIONA UM ITEMNO TOPO DA PILHA"""
        self.items.append(item)

    def pop(self):
        """REMOVE E RETORNA O ITEM DO TOPO DA PILHA"""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        """RETORNA O ITEM DO TOPO DA PILHA SEM REMOVE-LO"""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def size(self):
        """RETORNA O NUMERO DE ITENS NA PILHA"""
        return len(self.items)

    def __str__(self):
        """RETORNA UMA REPRESENTAÇAO EM STRING DA PILHA"""
        return str(self.items)

    def __repr__(self):
        """Retorna uma representação em string da pilha."""
        result = ''
        for item in reversed(self.items):
            result += f'\n|{item}|'
        return result
def verificar_parenteses_balanceados(exp: str) -> bool:
    pilha=Stack

    for c in exp:
        if c == '(':
            pilha.push(c)
        elif c == ')':
            if pilha.size() == 0:
                return False
            else:
                pilha.pop()

    return pilha.is_empty()

exp = '(A + B) + (C + D)'
print(verificar_parenteses_balanceados())
