#Nível com maior soma

#Nao recursivo
def nivel_maior_soma(root):
    if root is None:
        return -1
    
    fila = Queue(limit=100)
    fila.enQueue(root)
    
    nivel_maior = 0
    maior_soma = float('-inf')
    nivel_atual = 0

    while not fila.isEmpty():
        tamanho = fila.size
        soma_nivel = 0
        
        for _ in range(tamanho):
            no = fila.deQueue()
            soma_nivel += no.data
            if no.left:
                fila.enQueue(no.left)
            if no.right:
                fila.enQueue(no.right)
        
        if soma_nivel > maior_soma:
            maior_soma = soma_nivel
            nivel_maior = nivel_atual
        
        nivel_atual += 1

    return nivel_maior
