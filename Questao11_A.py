#Numero de nos da arvore binaria

#Recursivo
def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

#Nao recursivo
def count_nodes_iter(root):
    if root is None:
        return 0
    
    fila = Queue()
    fila.enQueue(root)
    contador = 0
    
    while not fila.isEmpty():
        no = fila.deQueue()
        contador += 1
        if no.left:
            fila.enQueue(no.left)
        if no.right:
            fila.enQueue(no.right)
    
    return contador

