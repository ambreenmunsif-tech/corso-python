# dizionari
# come una lista ha indici e valori,
# un dizionario ha chiavi e valori
 
# dizionario vuoto
 
# dizionario con coppie K:V
paesi = {
    "IT":"Italy",
    "FR":"France",
    "ES":"Spain",
}
# len()
# restituisce quante coppie contiene
print(len(paesi))
 
# accesso con dict[K]
print('paese IT:',paesi['IT'])
# accesso con get(K,msg)
# come sopra ma posso includere un messaggio in caso non trovo la chiave
print(paesi.get('FR','paese non trovato'))
print(paesi.get('DE','paese non trovato'))
 
# update({})
# aggiunta di coppie K:V
paesi.update({'JP':'Japan','HK': 'Hong Kong'})
print(paesi)
# pop(K)
# rimuove la chiave K e il valore associato
paesi.pop('JP')
print(paesi)
# type(tpl)
print(type(paesi))
 
 
# sets
# collezioni non ordinate, senza duplicati
# gli elementi non hanno indice, non si possono cambiare
# ma posso aggiungerli o eliminarli
numeri = {10,20,30,40}
print('numeri',numeri)
# non posso accedere direttamente agli elementi,
# ma posso usare:
# - cicli (vediamo più avanti)
# - in
 
# add(e)
# aggiunge l'elemento e
numeri.add(10)
numeri.add(50)
numeri.add(50)
print(numeri)
 
# remove(e)
# rimuove l'elemento e
numeri.remove(10)
print(numeri)
# discard(e)
# rimuove l'elemento e ma non genera errori
numeri.discard(100)
print(numeri)
# convertire lista in set
# utile per rimuovere duplicati
nomi = ['luca','Andrea','Luca','Mario','Roberto']
print(set(nomi))
 
 
 