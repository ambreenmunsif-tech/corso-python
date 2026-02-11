# liste [a,b,c]
# collezioni di valori ordinati


# lista vuota
vuota =[]
print(vuota)
# Lista con numeri
numeri = [10,20,30,40,50]
print(numeri)
# Lista con stringhe
colori =['nero','bianco','rosso','verde']
print(colori)
# Concatenazione di liste
nuova = numeri + colori
print(nuova)

# len(lst)
# restituisce la lunghezza della lista
print('lunghezza numeri:',len(numeri))
print('lunghezza colori:',len(colori))

# list(str)
# crea una lista di caratteri da una stringa
stringa = 'ciao'
lista = list(stringa)
print(lista)

# lista[i]
# accede in lettura o scrittura
# all'elemento in posizione i
print('primo elemento:',numeri[0])
print('secondo elemento:',numeri[1])
print('ultimo elemento:',numeri[-1])
numeri[0] = 70
print(numeri)

# slicing [:::]
# restituisce una nuova lista estratta da un'altra
print(numeri[0:2])
# metodi delle liste

# lst.append(v)
# inserisce in coda il valore v
numeri.append(80)
print('numeri:',numeri)

# lst.insert(p,v)
# inserisce l'elemento v nella posizione p
numeri.insert(1,100)
print('numeri:',numeri)

# lst.pop(p)
# restituisce l'elemento in posizione p
# di default p = -1

print(numeri.pop(0))
print('numeri: ',numeri)
print(numeri.pop()) # -1
print('numeri: ',numeri)
 
# remove(v)
# rimuove l'elemento v, se presente
numeri.remove(20)
print('numeri: ',numeri)
 
# sort(): Ordina la lista
numeri.sort()
print('numeri: ',numeri)
 
# reverse(): Inverte l'ordine degli elementi
numeri.reverse()
print('numeri: ',numeri)
 
# extend(lst): aggiunge elementi di un'altra lista
colori = ['verde','giallo']
numeri.extend(colori)
print('numeri: ',numeri)
 
# lst1 = lst
# copy by reference (stessa lista in 2 variabili diverse)
numeri = [30, 40, 50, 100]
nuova = numeri
print('primo elemento di nuova:',nuova[0])
 
# lst1 = lst[:]
# clone (clone by value)
# ho una nuova lista (indipendente) con gli stessi valori di a
nuova = numeri[:]
print('primo elemento di nuova:',nuova[0])
 
# sorted(lst)
# restituisce una lista ordinata
colori = ['yellow','brown','pink','white']
print('colori:',colori)
sorted_colors = sorted(colori)
print('colori ordinati:',sorted_colors)
 
# creare una lista da una stringa con separatore s
# str.split(s)
path = "documents/photos/holiday/diddy"
lista = path.split('/')
print(lista)
 
# type(lst)
print(type(lista))
 