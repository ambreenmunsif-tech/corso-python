# tuple (a,b,c)
# come le liste ma sono immutabili
 
# Tupla di numeri con parentesi
numeri = (10,20,30,)
print(numeri)
# Tupla di stringhe senza parentesi
colori = ('verde','rosso','bianco')
print(colori)
# len(tpl)
# restituisce lunghezza
print(len(colori))
# Accesso in lettura agli elementi
print('primo colore:',colori[0])
# Slicing
print(colori[:2])
# Concatenazione di tuple
nuova = numeri + colori
print(nuova)
# sorted(tpl)
# restituisce una tupla ordinata
colori_ordinati = sorted(colori)
print(colori_ordinati)
# unpacking
# estarre gli elementi da una lista o tupla per assegnarli a più variabili
print(colori)
a,b,c = colori
print('a:',a)
print('b:',b)
print('c:',c)
 
# type(tpl)
print(type(colori))