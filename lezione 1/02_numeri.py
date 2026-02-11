# variabili numeriche intere

# dichiarazione
n = 10
# visualizzazione
print(n)
# modifica
n = 5
print(n)

# stampa con concatenazione (uso della virgola)
print("n:",n)
# numeri decimali
prezzo = 120.99
print("prezzo:€", prezzo)
# operazioni aritmetiche (variabili dipendenti e indipendenti)
x = 10
y = 5
print("x:",x,"y:",y)
somma = x + y
print("somma:", somma)


sottrazione =x-y
print("sottrazione:",sottrazione)

multiplicazione = x*y
print("multiplicazion:",multiplicazione)

divisione= x/y
print("divisione:",divisione)


# scorciatoie per le operazioni aritmetiche (es: +=)
pezzi = 10
print("pezzi:", pezzi)
pezzi = pezzi + 5# aggiungo 5 pezzi a quelli che c'erano
print("pezzi:", pezzi)
pezzi += 5 
print("pezzi:", pezzi)

	
# operatore type
print(type(10))
print(type(10.9))
print(type(pezzi))
print(type("ciao"))

# round(v[,n])

# arrotonda il numero a n cifre decimali

# operatore type

prezzo = 90.45
print('prezzo: ',prezzo)
print('prezzo arrotondato:',round(prezzo))
print('prezzo arrotondato:',round(prezzo,1))


