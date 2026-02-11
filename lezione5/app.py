from flask import Flask,render_template,request

app = Flask(__name__)

dettagli = [
        {"codice": "A01", "nome": "Prodotto 1", "prezzo": 19.99,"foto":"immagine1.jpg"},
        {"codice": "B02", "nome": "Prodotto 2", "prezzo": 34.50,"foto":"immagine2.jpg"},
        {"codice": "C03", "nome": "Prodotto 3", "prezzo": 59.90,"foto":"immagine3.jpg"},
        {"codice": "D04", "nome": "Prodotto 4", "prezzo": 25.00,"foto":"immagine4.jpg"}
    ]


@app.route("/")
def home():
    return render_template(
        'index.html',
        numero=100,
        nome='Mike',
        prezzo = 123.456,
        stile = 'color:red;text-align:center;'
        )

@app.route("/azienda")
def azienda():
    colori = ['giallo','rosso','verde','blu']
    return render_template(
        'azienda.html',
        numero = 50,
        colori = colori
        )

@app.route("/prodotti")
def prodotti():
    elenco = ['maglia','pantaloni','scarpe','gonna']
    
    return render_template(
        'prodotti.html',
        elenco=elenco,
        dettagli=dettagli)

@app.route("/prodotti/<string:id>")
def mostra_dettagli(id):
    prodotto_dettagliato = None
    for p in dettagli:
        if p["codice"] == id:
            prodotto_dettagliato = p
            break    
    return render_template(
        'dettagli.html',
        prodotto_dettagliato=prodotto_dettagliato
        )

@app.route("/contatti")
def contatti():
    return render_template('contatti.html')

@app.route("/recupero", methods = ["POST"])
def recupero():
    dati = {
        "nome":request.form.get("nome"),
        "cognome":request.form.get("cognome"),
        "email":request.form.get("email"),
        "testo":request.form.get("testo")
        }
    return render_template("risposta.html",dati=dati)



