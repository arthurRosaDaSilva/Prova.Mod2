from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/soma/valor1=<int:n1>/valor2=<int:n2>') # definindo uma rota
def soma(n1,n2):
    return f'Somando os valores {n1} e {n2} = {n1 + n2}'

@app.route('/dividir/valor1=<int:n1>/valor2=<int:n2>') # definindo uma rota
def divisao(n1,n2):
     # resultado = n1 + n2
     if n2 == 0:
         return f'Esta invalido'
     else:
         return f'dividindo os valores {n1} e {n2} = {n1 / n2}'

@app.route('/multiplicar/valor1=<int:n1>/valor2=<int:n2>') # definindo uma rota
def multiplicacao(n1,n2):
     # resultado = n1 + n2
     return f'multiplicando os valores {n1} e {n2} = {n1 * n2}'

@app.route('/subtrair/valor1=<int:n1>/valor2=<int:n2>') # definindo uma rota
def subtracao(n1,n2):
     # resultado = n1 + n2
     return f'Subtraindo os valores {n1} e {n2} = {n1 - n2}'


if __name__ == "__main__":
    app.run(debug=True)