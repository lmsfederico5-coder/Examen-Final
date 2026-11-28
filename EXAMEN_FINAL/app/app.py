from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    descuento = None
    total = None
    totalConDcto = None
    edad = None

    if request.method == 'POST':
        nombre = request.form['nombre1']
        edad = int(request.form['edad1'])
        total = int(request.form['tarros1']) * 9000

        if edad >= 18 and edad <= 30:
            descuento = total * 0.15
            totalConDcto = total - descuento
        elif edad > 30:
            descuento = total * 0.25
            totalConDcto = total - descuento
        else:
            descuento = 0
            totalConDcto = total - descuento

    return render_template('ejercicio1.html', nombre=nombre, total=total, descuento=descuento, totalConDcto=totalConDcto)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['nombreUsuario']
        contrasena = request.form['contrasena']

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido Administrador juan'
        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido Usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)
