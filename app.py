import ipaddress
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)


# Remediación 1: Consulta parametrizada (evita SQL Injection CWE-89)
@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username")
    if not username:
        return "Falta el parámetro username", 400

    conn = sqlite3.connect("usuarios.db")
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return str(cursor.fetchall())
    finally:
        conn.close()


# Remediación 2: Validación de IP + lista de argumentos sin shell=True (evita Command Injection CWE-78)
@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "").strip()
    try:
        ip_valida = str(ipaddress.ip_address(ip))
    except ValueError:
        return "Dirección IP inválida", 400

    resultado = subprocess.check_output(
        ["ping", "-c", "1", ip_valida],
        shell=False,
        text=True,
        timeout=5,
    )
    return resultado


if __name__ == "__main__":
    app.run(debug=False)
