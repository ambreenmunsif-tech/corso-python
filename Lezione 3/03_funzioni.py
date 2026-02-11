# funzioni

# definizione e richiamo
# def fn():
#   istruzioni della funzione
def stampa():
    print('stampa...')
    print('...qualcosa')
stampa() # richiamo la finzione

# fn con parametri
def saluta(nome):
    print('ciao',nome)

saluta('mike')
saluta('lara')

def ripeti(testo,n):
    for i in range(n):
        print(testo)

ripeti('ciao',3)
ripeti('hello',2)

# valore di ritorno
def calcola_media(a,b):
    media = (a + b) / 2
    return media
print('media:', calcola_media(10,5))
print('media:', calcola_media(4,8))


# parametri con valori predefiniti
# def fn(p=valore):
def presentati(nome='ospite'):
    print('buongiorno',nome)
presentati('Alessia')
presentati()#non indico il nome

# parametri variabili
# def fn(*p)
def somma(*n):
    numeri = list(n)
    somma =0
    for i in numeri:
        somma += i
        print('somma:',somma)

somma(10,20,30)

# documentare fn con docstring
def calcola_sconto(prezzo,sconto):
    '''
    Funzione che calcola un prezzo scontato
    Docstring for calcola_sconto
    
    :param prezzo: Description
    :param sconto: Description
    '''
    return prezzo - prezzo*sconto
print('prezzo scontato:',calcola_sconto(120,0.3))

# istruzione 'pass'
def calcola():
    pass
# si mette in un blocco indentato
# per evitare errori di compilazione 
# quando manca il codice di una fn, if, ciclo, ecc

# built-in functions
# sum(lst)
# restituisce la somma dei valori passati

# min(lst)
# restituisce il minimo dei valori passati

# max(lst)
# restituisce il massimo dei valori passati

def conta(*n):
    numeri = list(n)
    print('somma:',sum(numeri))
    print('minimo:',min(numeri))
    print('massimo:',max(numeri))

conta(4,8,2,10)