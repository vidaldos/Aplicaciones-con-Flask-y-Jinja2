from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/contacto', methods=['GET', 'POST'])
def contacto():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        mensaje = request.form['mensaje']

        print(nombre, correo, mensaje)

        return redirect(url_for('inicio'))

    return render_template('contacto.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)