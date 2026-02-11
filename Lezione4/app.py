# importiamo Flask dal package flask
from flask import Flask,render_template
# definiamo il costruttore del web server, passandogli il nome dell’applicazione
app =Flask(__name__)
# imposto una funzione che mostra un messaggio di testo (una stringa) quando navighiamo nella rotta di default “/”
@app.route("/")
def welcome():
    return 'Benvenuto su Flask!'
# imposto un’altra funzione che mostra degli elementi HTML (sempre come stringa) quando navighiamo in un altro percorso
@app.route("/html")
def mostra_html():
    return "<h1>Titolo</h1><p>Paragrafo</p>"
# definisco un contatore numerico
contatore = 0
# imposto una funzione che mostra quante volte viene visualizzata la pagina, mostrando il contatore che si aggiorna ad ogni richiesta. Attenzione: per accedere ad una variabile dichiarata fuori da una funzione, dobbiamo usare la keyword ‘global’
@app.route("/conta")
def mostra_contatore():
    global contatore
    contatore += 1
    return "Visite alla pagina: "+str(contatore)
# imposto una funzione che mostra una pagina HTML statica, presente nella cartella ‘templates’
@app.route("/pagina")
def vedi_pagina():
    return render_template("pagina.html")
# definisco delle rotte che posso raggiungere mediante link dalla pagina HTML
