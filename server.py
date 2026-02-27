from flask import Flask, render_template, request

app = Flask (__name__)

@app.route("/")
def home():
    return render_template ("index.html")

@app.route ("/registrar")
def registrar():
    return render_template ("registrar.html")

@app.route ("/registrar_user", methods=["post"])
def registrar_user ():
    id = request.form.get ("id")
    name = request.form.get ("name")
    profesion = request.form.get ("profesion")
    return f"id: {id}  name: {name}  profesión: {profesion}"

@app.route ("/consultar")
def consultar ():
    return render_template ("consultar.html")

@app.route ("/consultar_user", methods=["post"])
def consultar_user ():
    identificacion = request.form.get ("ident")
    return "<h1> Consulta realizada </h1>"

if __name__ == "__main__":
    print ("servidor iniciado")
    app.run(port=3000, debug=True)


    