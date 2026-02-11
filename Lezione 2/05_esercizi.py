# Esercizio 1
# Crea una lista chiamata spesa con tre elementi: "pane", "latte", "uova".
# Aggiungi "pasta" alla fine della lista usando un metodo specifico.
# Sostituisci "uova" con "cioccolato" usando l'indice (le uova sono in posizione 2).
# Stampa la lunghezza finale della lista e tutti gli elementi contenuti.

# Creazione lista
spesa = ["pane", "latte", "uova"]

# Aggiunta elemento alla fine
spesa.append("pasta")

# Sostituzione tramite indice (Python conta da 0, quindi "uova" è all'indice 2)
spesa[2] = "cioccolato"

# Output
print(f"Lunghezza lista: {len(spesa)}")
print(f"Contenuto: {spesa}")

# Esercizio 2
# Crea una tupla chiamata punto_gps che contenga due valori float: 45.4642 (Latitudine) e 9.1900 (Longitudine).
# Esegui l'unpacking della tupla in due variabili separate: lat e lon.
# Stampa un messaggio che mostri le due variabili (es: "Lat: 45.4642, Lon: 9.19").

punto_gps = (45.4642, 9.1900)

# Unpacking: assegniamo i valori della tupla a variabili singole
lat, lon = punto_gps

# Stampa formattata
print(f"Lat: {lat}, Lon: {lon}")

# Esercizio 3
# Crea un dizionario 'prodotto' con queste chiavi: "nome" (valore "Laptop") e "prezzo" (valore 800).
# Aggiungi una nuova chiave "scorta" con valore 10.
# Applica uno sconto del 20% al prezzo: sovrascrivi il valore della chiave "prezzo" moltiplicandolo per 0.8.
# Stampa il dizionario aggiornato.
# Creazione tupla
# Creazione dizionario
prodotto = {
    "nome": "Laptop",
    "prezzo": 800
}

# Aggiunta nuova chiave
prodotto["scorta"] = 10

# Calcolo sconto (800 * 0.8 = 640)
prodotto["prezzo"] *= 0.8

# Stampa
print(prodotto)

# Esercizio 4
# Abbiamo una lista di ID utenti che hanno visitato un sito, con alcuni duplicati: # visitatori_lista = [101, 102, 101, 103, 102, 104].
# Converti questa lista in un set chiamato visitatori_unici
# Aggiungi un nuovo visitatore (ID 105) al set e stampa il set aggiornato.



visitatori_lista = [101, 102, 101, 103, 102, 104]

# Conversione in set (i duplicati spariscono qui)
visitatori_unici = set(visitatori_lista)

# Aggiunta elemento
visitatori_unici.add(105)
print(visitatori_unici)

# Input utente e controllo presenza
# Nota: convertiamo l'input in int perché gli ID nel set sono numeri interi
# Chiedi all'utente di inserire un ID da tastiera (input) e stampa un valore Booleano (True/False) che indichi se quell'ID è già presente nel set visitatori_unici.

nuovo_id = int(input("Digita un ID: "))
print('ID già presente?', nuovo_id in visitatori_unici)
visitatori_unici.add(nuovo_id)
print(visitatori_unici)

