from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            nota1 = float(request.form['nota1'])
            nota2 = float(request.form['nota2'])
            nota3 = float(request.form['nota3'])
            asistencia = float(request.form['asistencia'])

            # Validar rangos
            if not (10 <= nota1 <= 70) or not (10 <= nota2 <= 70) or not (10 <= nota3 <= 70):
                return render_template('ejercicio1.html', error="Las notas deben estar entre 10 y 70")

            if not (0 <= asistencia <= 100):
                return render_template('ejercicio1.html', error="La asistencia debe estar entre 0 y 100")

            # Calcular promedio
            promedio = round((nota1 + nota2 + nota3) / 3, 1)

            # Determinar estado
            if promedio >= 40 and asistencia >= 75:
                estado = "APROBADO"
                clase_estado = "aprobado"
            else:
                estado = "REPROBADO"
                clase_estado = "reprobado"

            return render_template('resultado.html',
                                   ejercicio=1,
                                   promedio=promedio,
                                   asistencia=asistencia,
                                   estado=estado,
                                   clase_estado=clase_estado)

        except ValueError:
            return render_template('ejercicio1.html', error="Por favor ingresa valores numéricos válidos")

    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1'].strip()
        nombre2 = request.form['nombre2'].strip()
        nombre3 = request.form['nombre3'].strip()

        # Validar que se ingresaron nombres
        if not nombre1 or not nombre2 or not nombre3:
            return render_template('ejercicio2.html', error="Por favor ingresa los tres nombres")

        # Encontrar el nombre más largo
        nombres = [nombre1, nombre2, nombre3]
        nombre_mas_largo = max(nombres, key=len)
        cantidad_caracteres = len(nombre_mas_largo)

        return render_template('resultado.html',
                               ejercicio=2,
                               nombre_mas_largo=nombre_mas_largo,
                               cantidad_caracteres=cantidad_caracteres,
                               todos_nombres=nombres)

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)