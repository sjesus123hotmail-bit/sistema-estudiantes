from flask import Flask, jsonify, request

app = Flask(__name__)

#1

@app.route('/')
def home():
    return "Bienvenido al sistema de estudiantes"    

# devuelve en json
@app.route('/curso')
def curso():
    return {'curso': 'Gestion de estudiantes', 'semestre':'II-2025' ,'estudiante': 'Jesus Rodrigo Saavedra'}
    
    
#2

estudiantes = [
    {'id': 1, 'nombre': 'Ana Flores', 'carrera': 'Auditoria'},
    {'id': 2, 'nombre': 'Luis loza', 'carrera': 'Sistemas'},
    {'id': 3, 'nombre': 'Marta pinto', 'carrera': 'Derecho'},
]

@app.route('/estudiantes', methods=['GET'])
def listar_estudiantes():
    return jsonify(estudiantes)

@app.route('/estudiantes/<int:estudiante_id>', methods=['GET'])
def obtener_estudiante(estudiante_id):
    estudiante = None
    for e in estudiantes:
        if e['id'] == estudiante_id:
            estudiante = e
            break
    if estudiante:
        return jsonify({
            'mensaje': 'Estudiante encontrado correctamente',
            'estudiante': estudiante
        }), 200
    return jsonify({'Error': 'Estudiante no encontrado'}), 404


@app.route('/estudiantes', methods=['POST'])
def crear_estudiante():
    nuevo_estudiante = {
        'id': len(estudiantes) + 1,
        'nombre': request.json.get('nombre'),
        'carrera': request.json.get('carrera')
    }
    estudiantes.append(nuevo_estudiante)
    return jsonify({
        'mensaje': 'Estudiante agregado correctamente',
        'estudiante': nuevo_estudiante
    }), 201


@app.route('/estudiantes/<int:estudiante_id>', methods=['DELETE'])
def eliminar_estudiante(estudiante_id):
    global estudiantes  
    estudiante = next((e for e in estudiantes if e['id'] == estudiante_id), None)
    if estudiante: 
        estudiantes = [e for e in estudiantes if e['id'] != estudiante_id]
        return jsonify({'Mensaje': 'Estudiante eliminado correctamente'}), 200
    else: 
        return jsonify({'Error': 'Estudiante no encontrado'}), 404


if __name__ == '__main__':
    app.run(debug=True)