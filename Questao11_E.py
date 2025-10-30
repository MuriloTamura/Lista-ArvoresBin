#Profundidade de um nó específico

#Recursivo
def profundidade(root, valor, nivel=0):
    if root is None:
        return -1
    if root.data == valor:
        return nivel
    esquerda = profundidade(root.left, valor, nivel + 1)
    if esquerda != -1:
        return esquerda
    return profundidade(root.right, valor, nivel + 1)


#Nao recursivo
def profundidade_iter_custom(root, valor):
    if root is None:
        return -1
    
    fila = Queue(limit=100)
    fila.enQueue((root, 0))  # tupla (nó, nível)

    while not fila.isEmpty():
        no, nivel = fila.deQueue()
        if no.data == valor:
            return nivel
        if no.left:
            fila.enQueue((no.left, nivel + 1))
        if no.right:
            fila.enQueue((no.right, nivel + 1))
    
    return -1
