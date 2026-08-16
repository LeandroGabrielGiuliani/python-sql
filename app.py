import pymysql

# 1. CONEXIÓN (Ahora usamos pymysql, que suele ser más estable)
conexion = pymysql.connect(
    host="localhost",
    user="python",
    password="",
    database="python"
)

cursor = conexion.cursor()

# 2. CREAMOS LA TABLA
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tecnologias (
        id INT AUTO_INCREMENT PRIMARY KEY,
        lenguaje VARCHAR(255) NOT NULL,
        enfoque VARCHAR(255) NOT NULL
    )
""")

# 3. INSERTAMOS UN DATO
cursor.execute(
    "INSERT INTO tecnologias (lenguaje, enfoque) VALUES (%s, %s)", 
    ("Python", "Backend")
)
conexion.commit()

# 4. LEEMOS PARA CONFIRMAR
cursor.execute("SELECT * FROM tecnologias")
for fila in cursor.fetchall():
    print(f"ID: {fila[0]} | Lenguaje: {fila[1]} | Enfoque: {fila[2]}")

conexion.close()