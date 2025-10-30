#Soma do conteúdo dos nós

#Recursivo
def sum_nodes(root):
    if root is None:
        return 0
    return root.data + sum_nodes(root.left) + sum_nodes(root.right)

#Nao recursivo
def sum_nodes_iter(root):
    if root is None:
        return 0
    
    fila = Queue()
    fila.enQueue(root)
    soma = 0
    
    while not fila.isEmpty():
        no = fila.deQueue()
        soma += no.data
        if no.left:
            fila.enQueue(no.left)
        if no.right:
            fila.enQueue(no.right)
    
    return soma

