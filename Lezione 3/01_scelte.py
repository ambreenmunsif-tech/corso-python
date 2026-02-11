# scelte

# if(condizione):
#   istruzione se condizione vera
n = int( input('Digita un numero maggiore di 10: '))
if (n > 10):
    print(n)
# if(condizione):
#   istruzione se condizione vera
# else:
#   istruzione se condizione falsa
nome = input('come ti chiami?')
if(nome == 'maria'):
    print('buongiorno capo!')
else:
    print('Buongiorno '+nome+'!')

# if(condizione1):
#   istruzione se condizione1 vera
# elif(condizione2):
#   istruzione se condizione2 vera
# else:
#   istruzione se entrambe condizioni false

cibo = 'patatine'
if(cibo == 'panino'):
    print('hai mangiato un panino')
elif(cibo == 'pizza'):
    print('hai mangiato la pizza')
else:
    print('hai mangiato ', cibo)

# operatori logici nelle condizioni

parola = input('digita una parola:')
if(parola[0] == 'a' and len(parola) > 4):
    print(f'{parola} è corretta')
else:
    print(f'{parola} non è corretta')
