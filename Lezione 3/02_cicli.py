# cicli

# range(n) restituisce una sequenza di numeri da zero a n-1
# utile per popolare liste, tuple, ecc
numeri = list(range(7))
print('numeri', numeri)

# range(a,b) restituisce una sequenza di numeri da a fino a b-1
valori = tuple(range(1,11))
print('valori:',valori)

# range(a,b,c) restituisce una sequenza di numeri da a fino a b-1, 
# indicando lo step c
numeri_pari = list(range(0,11,2))
print('numeri pari:',numeri_pari)

# ciclo "for in range"
# for i in range(n)
#   istruzioni per ciascun valore di i
for n in range(5):
    print('ciao',n)


# ciclo "for each" per scorrere lista/tupla/set
# for e in lst
numeri = [10,20,5,9,50]
for n in numeri:
    print(n,' ',end='')
    print(n)

# variante con indice di posizione
# for i,e in enumerate(lst)
# i indica la posizione del numero
#n indica il numero nella lista
for i,n in enumerate(numeri):
    print(f'numero {i}: {n}')

# while condizione:
#   istruzioni se condizione vera
#   incremento contatore

n = 0
while n<5:
    print('ciao',n)
    n += 1