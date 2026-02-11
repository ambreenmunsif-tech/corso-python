from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dati in memoria
prodotti = [
    {"id": 1, "nome": "Laptop", "prezzo": 1200},
    {"id": 2, "nome": "Mouse", "prezzo": 25.69}
]

# HOME: Visualizza la tabella (READ)
@app.route('/')
def index():
    return render_template('index.html', prodotti=prodotti)

# AGGIUNGI: Mostra il form e salva i dati (CREATE)
@app.route('/aggiungi', methods=['GET', 'POST'])
def aggiungi():
    if request.method == 'POST':
        # decido id prodotto
        if prodotti:
            # Se la lista NON è vuota
            ultimo_prodotto = prodotti[-1]
            nuovo_id = ultimo_prodotto["id"] + 1
        else:
            # Se la lista è vuota
            nuovo_id = 1
        # creo il nuovo prodotto
        nuovo_prodotto = {
            "id": nuovo_id,
            "nome": request.form.get("nome"),
            "prezzo": request.form.get("prezzo")
        }
        # aggiungo il prodotto alla lista
        prodotti.append(nuovo_prodotto)
        return redirect(url_for('index')) # Torna alla home
    return render_template('aggiungi.html')

# MODIFICA: Carica i dati nel form e salva (UPDATE)
@app.route('/modifica/<int:id>', methods=['GET', 'POST'])
def modifica(id):
    # Cerchiamo il prodotto
    prodotto = None
    for p in prodotti:
        if p["id"] == id:
            prodotto = p
            break  # Trovato! Esco dal ciclo
    if request.method == 'POST':
        prodotto['nome'] = request.form.get("nome")
        prodotto['prezzo'] = request.form.get("prezzo")
        return redirect(url_for('index')) # vai alla pagina iniziale
    return render_template('modifica.html', prodotto=prodotto)

# ELIMINA: Rimuove e reindirizza (DELETE)
@app.route('/elimina/<int:id>')
def elimina(id):
    # Cerchiamo il prodotto
    prodotto = None
    for p in prodotti:
        if p["id"] == id:
            prodotto = p
            break  # Trovato! Esco dal ciclo
    if prodotto:
        # tolgo il prodotto dalla lista
        prodotti.remove(prodotto)
    return redirect(url_for('index'))


