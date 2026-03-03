from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_conn():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="contrasena",
        database="testdb",
        port=3306
    )

# --- Rutas de la API (Servicios CRUD) ---

@app.route('/jedis', methods=['POST'])
def crear_jedi():
    data = request.get_json()
    nombre = data.get('nombre_jedi')
    email = data.get('email_jedi')

    if not nombre or not email:
        return jsonify({"mensaje": "Faltan datos (nombre o email)"}), 400

    conn = None
    cursor = None
    try:
        conn = get_conn()
        cursor = conn.cursor()

        sql = "INSERT INTO jedi (nombre_jedi, email_jedi) VALUES (%s, %s)"
        cursor.execute(sql, (nombre, email))
        conn.commit()
        return jsonify({"mensaje": "Jedi creado con éxito"}), 201

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"mensaje": f"Error al crear: {e}"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


@app.route('/jedis', methods=['GET'])
def obtener_jedi():
    conn = None
    cursor = None
    try:
        conn = get_conn()
        cursor = conn.cursor(dictionary=True)

        sql = "SELECT id_jedi, nombre_jedi, email_jedi FROM jedi"
        cursor.execute(sql)
        jedi = cursor.fetchall()
        return jsonify(jedi), 200

    except Exception as e:
        return jsonify({"mensaje": f"Error al leer: {e}"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


@app.route('/jedis/<int:id>', methods=['GET'])
def obtener_jedi_por_id(id):
    conn = None
    cursor = None
    try:
        conn = get_conn()
        cursor = conn.cursor(dictionary=True)

        # ✅ AQUÍ estaba tu bug: decía FROM therians
        sql = "SELECT id_jedi, nombre_jedi, email_jedi FROM jedi WHERE id_jedi = %s"
        cursor.execute(sql, (id,))
        jedi = cursor.fetchone()

        if jedi:
            return jsonify(jedi), 200
        return jsonify({"mensaje": "Jedi no encontrado"}), 404

    except Exception as e:
        return jsonify({"mensaje": f"Error al leer: {e}"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


@app.route('/jedis/<int:id>', methods=['PUT'])
def actualizar_jedi(id):
    data = request.get_json()
    nombre = data.get('nombre_jedi')
    email = data.get('email_jedi')

    if not nombre and not email:
        return jsonify({"mensaje": "No hay datos para actualizar"}), 400

    conn = None
    cursor = None
    try:
        conn = get_conn()
        cursor = conn.cursor()

        updates = []
        params = []

        if nombre:
            updates.append("nombre_jedi = %s")
            params.append(nombre)
        if email:
            updates.append("email_jedi = %s")
            params.append(email)

        sql = f"UPDATE jedi SET {', '.join(updates)} WHERE id_jedi = %s"
        params.append(id)

        cursor.execute(sql, tuple(params))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"mensaje": "Jedi no encontrado o sin cambios"}), 404

        return jsonify({"mensaje": "Jedi actualizado con éxito"}), 200

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"mensaje": f"Error al actualizar: {e}"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


@app.route('/jedis/<int:id>', methods=['DELETE'])
def eliminar_jedi(id):
    conn = None
    cursor = None
    try:
        conn = get_conn()
        cursor = conn.cursor()

        sql = "DELETE FROM jedi WHERE id_jedi = %s"
        cursor.execute(sql, (id,))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"mensaje": "Jedi no encontrado"}), 404

        return jsonify({"mensaje": "Jedi eliminado con éxito"}), 200

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"mensaje": f"Error al eliminar: {e}"}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)