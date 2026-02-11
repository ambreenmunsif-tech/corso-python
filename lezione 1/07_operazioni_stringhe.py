# operazioni con stringhe
s = "Mi chiamo Luca"

# len(str)
# restituisce lunghezza stringa
print('lunghezza s:',len(s))

# str[n]
# restituisce carattere in posizione n
print('carattere in posizione 0:',s[0])
print('carattere in posizione 10:',s[10])
print('carattere in posizione -1:',s[-1])


# str[a:b:c]
# slicing = estrae una stringa
# a = inizio
# b = fine
# c = step (default 1)
print(s[0:1])
print(s[0:2])
print(s[3:9])
print(s[0::2])

# moltiplicazione di stringhe
s = 'ABC'
print('s:',s)
print('s * 3:',s*3)
# operatore in
# x in str
# restituisce True se x è contenuta nella stringa
# case sensitive !!!
s = "Ho visto un gatto"
print('s contiene gatto','gatto'in s)
print('s contiene cane','cane'in s)

# metodi delle stringhe

# str.upper()
# restituisce stringa in maiuscolo
s = 'aBcDeF'
print('maiuscole',s.upper())

# str.lower()
# restituisce stringa in maiuscolo
print('minuscole',s.lower())

# str.replace(x,y)
# restituisce stringa con y al posto di x
s = 'Mi chiamo Luca'
print(s.replace('Luca','Sonia'))
# str.find(x)
# restituisce posizione di x, altrimenti -1
print(s.find('Luca'))
print(s.find('chiamo'))
print(s.find('Maria'))# non c'è Maria -> -1





