#Altura da árvore

#Recursivo
def altura(root):
    if root is None:
        return -1  # altura da árvore vazia
    return 1 + max(altura(root.left), altura(root.right))


#Nao recursivo
def altura_iter(root):
    if root is None:
        return -1
    
    fila = Queue(limit=100)
    fila.enQueue(root)
    altura = -1

    while not fila.isEmpty():
        tamanho = fila.size
        for _ in range(tamanho):
            no = fila.deQueue()
            if no.left:
                fila.enQueue(no.left)
            if no.right:
                fila.enQueue(no.right)
        altura += 1

    return altura
