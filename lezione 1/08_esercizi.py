# Esercizi

# Esercizio 1
# Dichiara una variabile chiamata 'nome' con il valore 'Alice' e una chiamata 'eta' con il valore 25. Scrivi l'istruzione che stampa esattamente: 'Alice ha 25 anni'

nome = 'Alice'
age = 25
print(f"{nome} ha {age} anni")
# Esercizio 2
# memorizzare i valori 3 e 7 rispettivamente nelle variabili “n1” ed “n2”;
# indicare in un’unica stampa un valore booleano dato dal controllo della seguente condizione:
# il valore dovrà essere vero (true) se n1 è maggiore di n2 oppure se n2 è diverso da zero.
n1 = 3
n2 = 7
print(n1 > n2 or n2 != 0)

# Esercizio 3
# Data la stringa s = "Python Coding", quale operazione di slicing restituisce solo la parola "Python"?
s = "Python Coding"
print(s[0:6])
print(s[:6])
# Esercizio 4
# Chiedi all'utente di digitare un numero e mostra il suo doppio
n = int(input('Digita un numero: '))
print('n:',n)
print('doppio:',n * 2)
# Esercizio 5
# Chiedi all'utente di inserire 2 numeri diversi e mostra la media
n1 = int(input("digita il primo numero: "))
n2 = int(input("digita il secondo numero: "))
media = (n1 + n2) / 2
print('la media è',media)
