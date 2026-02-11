# variabili booleane

# dichiarazione
acceso = True
print("è acceso?",acceso)
privato = False
print("è privato?",privato)

# bool(v)
# interpreta il valore come boolean
print(bool(23))
print(bool(0))

# confronti tra variabili e valori (minore, maggiore, uguale, ecc)
n = 5
print('n è uguale a 10',n == 10)
print('n è uguale a 5',n == 5)
print('n è diverso da 8',n != 8)

x = 10
y = 5
print('x maggiore di y',x > y)
print('x minore o uguale y',x <= y)
x = 'aa'
y = 'ab'
print('x minore di y',x < y)

# negazione logica not
a = True
print('a:', a)
print('not a:', not a)
print('not a:',not(a)) 

# A and B -> congiunzione logica -> A * B

# A or B -> disgiunzione logica -> A + B
a = True
b = True
print('A AND B',a and b)
print('A or B',a or b)

 