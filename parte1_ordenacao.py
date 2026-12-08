vendas = []

def bubble_sort(lista):
    v = lista.copy()                 
    comparacoes = 0                   
    trocas = 0                       
    n = len(v)
    for i in range(n - 1):           
        for j in range(n - 1 - i):    
            comparacoes += 1          
            if v[j] > v[j + 1]:      
                v[j], v[j + 1] = v[j + 1], v[j]   
                trocas += 1
    return v, comparacoes, trocas

def insertion_sort(lista):
    v = lista.copy()
    comparacoes = 0
    trocas = 0
    for i in range(1, len(v)):        
        chave = v[i]                  
        j = i - 1                     
    
        while j >= 0 and v[j] > chave:
            comparacoes += 1
            v[j + 1] = v[j]           
            trocas += 1
            j -= 1
        if j >= 0:
            comparacoes += 1          
        v[j + 1] = chave              
    return v, comparacoes, trocas

def inserir():
    try:
        valor = float(input("Digite o valor da venda: "))
        vendas.append(valor)         
        print(f">> {valor} inserido!")
    except ValueError:
        print(">> Valor invalido, digite um numero.")


def mostrar():
    if not vendas:
        print(">> Nenhum valor cadastrado ainda.")
    else:
        print("Valores cadastrados:", vendas)


def ordenar(algoritmo, nome):
    if not vendas:
        print(">> Cadastre valores primeiro.")
        return
    ordenado, comparacoes, trocas = algoritmo(vendas)
    print(f"\n[{nome}]")
    print("Resultado ordenado:", ordenado)
    print(f"Comparacoes: {comparacoes} | Trocas: {trocas}")

def main():
    while True:
        print("\n===== REGISTRO DE VENDAS =====")
        print("1 - Inserir valor")
        print("2 - Mostrar valores")
        print("3 - Ordenar com Bubble Sort")
        print("4 - Ordenar com Insertion Sort")
        print("5 - Sair")
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            inserir()
        elif opcao == "2":
            mostrar()
        elif opcao == "3":
            ordenar(bubble_sort, "Bubble Sort")   
        elif opcao == "4":
            ordenar(insertion_sort, "Insertion Sort")  
        elif opcao == "5":
            print("Encerrando o programa. Ate mais!")
            break
        else:
            print(">> Opcao invalida.")

if __name__ == "__main__":
    main()
