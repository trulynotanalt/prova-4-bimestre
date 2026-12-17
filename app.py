from flask import Flask, render_template, request
from processamento import filtrar_oficinas, validar_grupo
from dados import oficinas
# 3. Importe aqui as duas funções de processamento.py.

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")
    
    oficinas_lista = None
    erro = None
    

    a = validar_grupo(texto)
    
    if a[0] == None:
        erro = a[1]
        return render_template("oficinas.html", pendente = False, resultado = oficinas_lista, erro = erro)
    ng = a[0]
    oficinas_lista = filtrar_oficinas(oficinas, ng)

    return render_template("oficinas.html", pendente=False, resultado = oficinas_lista, erro = erro)


if __name__ == "__main__":
    app.run()
