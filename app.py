from flask import Flask, render_template, request, abort

app = Flask(__name__)

# ─── Página principal ────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')


# ─── Ejercicio 1: Cálculo de pintura con descuento ──────────
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None

    if request.method == 'POST':
        try:
            nombre    = request.form['nombre'].strip()
            edad      = int(request.form['edad'])
            cantidad  = int(request.form['cantidad'])
        except (ValueError, KeyError):
            abort(400)

        if not nombre or edad < 0 or cantidad <= 0:
            abort(422)

        PRECIO_TARRO = 9000

        # Total sin descuento
        total_sin_descuento = cantidad * PRECIO_TARRO

        # Aplicamos descuento según edad
        if edad >= 18 and edad <= 30:
            porcentaje_descuento = 15
        elif edad > 30:
            porcentaje_descuento = 25
        else:
            porcentaje_descuento = 0

        descuento       = total_sin_descuento * (porcentaje_descuento / 100)
        total_con_descuento = total_sin_descuento - descuento

        resultado = {
            'nombre':              nombre,
            'total_sin_descuento': int(total_sin_descuento),
            'porcentaje':          porcentaje_descuento,
            'descuento':           int(descuento),
            'total_con_descuento': int(total_con_descuento)
        }

    return render_template('ejercicio1.html', resultado=resultado)


# ─── Ejercicio 2: Login de usuarios ─────────────────────────
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None

    # Usuarios registrados en el sistema
    USUARIOS = {
        'juan': {'password': 'admin', 'rol': 'administrador'},
        'pepe': {'password': 'user',  'rol': 'usuario'},
    }

    if request.method == 'POST':
        try:
            usuario    = request.form['usuario'].strip()
            contrasena = request.form['contrasena'].strip()
        except KeyError:
            abort(400)

        # Verificamos si el usuario existe y la contraseña es correcta
        if usuario in USUARIOS and USUARIOS[usuario]['password'] == contrasena:
            rol = USUARIOS[usuario]['rol']
            resultado = {
                'exito':   True,
                'mensaje': f'Bienvenido {rol} {usuario}'
            }
        else:
            resultado = {
                'exito':   False,
                'mensaje': 'Usuario o contraseña incorrectos'
            }

    return render_template('ejercicio2.html', resultado=resultado)


# ─── Manejadores de error ────────────────────────────────────
@app.errorhandler(400)
def error_400(e):
    return render_template('error.html', codigo=400,
                           mensaje="Datos enviados incorrectos."), 400

@app.errorhandler(404)
def error_404(e):
    return render_template('error.html', codigo=404,
                           mensaje="Página no encontrada."), 404

@app.errorhandler(422)
def error_422(e):
    return render_template('error.html', codigo=422,
                           mensaje="Los valores ingresados no son válidos."), 422


# ─── Iniciar la aplicación ───────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)
