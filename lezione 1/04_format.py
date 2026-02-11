# string interpolation / string formatter
codice = 'P001'
nome = 'piatto di vetro'
prezzo = 4.59
print("codice:",codice," nome:", nome," €",prezzo)
print(f"codice: {codice} nome: {nome} € {prezzo}")

# {v:.nf}
# formatta i numeri specificando n cifre decimali
prezzo = 123.456
print(f"prezzo: {prezzo}")
print(f"prezzo: {prezzo:.1f}")
print(f"prezzo: {prezzo:.2f}")
