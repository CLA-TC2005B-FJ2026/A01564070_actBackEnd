# Actividad Backend

## Configuración de MySQL

### Iniciar la instancia de MySQL en Docker

Para iniciar una instancia de **MySQL** en un contenedor Docker, ejecuta el siguiente comando en la terminal de tu **GitHub Codespace**:

```sh
docker run --name mysql-container -e MYSQL_ROOT_PASSWORD=contrasena -e MYSQL_DATABASE=testdb -p 3306:3306 -d mysql:latest
```

### Conectarse al contenedor a través de la herramienta de linea de comandos
```sh
docker exec -it mysql-container mysql -u root -p
```
Luego, ingresa la contraseña que configuraste (contrasena).

### Dentro de mysql ejecuta
```sh
USE testdb;
```

```sh
CREATE TABLE jedi (
    id_jedi INT AUTO_INCREMENT PRIMARY KEY,
    nombre_jedi VARCHAR(100) NOT NULL,
    email_jedi VARCHAR(100) UNIQUE NOT NULL
);
```

Para salir escriba *quit* y presione enter

# Probar código python que se conecta a servidor

### Instala conector python-MySQL
```sh
pip install mysql-connector-python
```

### En la terminal ejecuta
```sh
python crudMySQL.py
```
Esto creará un par de registros en la tabla

### Conectarse al contenedor a través de la herramienta de linea de comandos para verificar que se hayan insertado los datos
```sh
docker exec -it mysql-container mysql -u root -p
```
Luego, ingresa la contraseña que configuraste (contrasena).

Dentro de mysql:
```sh
SELECT * from jedi;
```
Para salir escriba *quit* y presione enter


# Hands-on: Generación de servicios web CRUD

Genera un archivo *wsjedi.py* donde, para la tabla jedi, genera:

1) Servicio web para consultar todos los jedis (método GET). Deberás probarlo así:
``` Bash
curl -X GET http://localhost:5000/jedis
```
2) Servicio web para consultar solo un jedi (método GET). Deberás probarlo así:
``` Bash
curl -X GET http://localhost:5000/jedis/1
```
3) Servicio web para crear solo un jedi (método POST). Deberás probarlo así:
``` Bash
curl -X POST http://localhost:5000/jedis \
     -H "Content-Type: application/json" \
     -d '{"nombre_jedi": "yoda", "email_jedi": "yoda@gmail.com"}'
```

Usa como ejemplo el archivo https://github.com/CLA-TC2005B-FJ2026/backend_simple/blob/main/web%20services/ws.py que revisamos en la sesión para que veas como generar los servicios. Al usar este código como base para tus servicios web, considera que el conector de mysql NO usa el parámetro *as_dict=True* al usar conn.cursor(), por lo que deberás quitarlo.

Para que veas como realizar la conexion, puedes revisar el archivo [crudMySQL.py](crudMySQL.py) de este repositorio

## Entregables

- Screenshot con terminal en donde se muestren la ejecución y los resultados de los 3 servicios web solicitados.
- URL de repositorio (copia de este repositorio y que incluya *wsjedi.py*. Es **IMPORTANTE** que realices COMMIT (siempre poniendo un mensaje) y SYNC para guardar cambios
