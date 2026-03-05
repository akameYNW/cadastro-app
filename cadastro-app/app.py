from flask import flask, request, jsonify, render_template, redirect, url_for
import re
import mysql.connector
import bcrypt

app = flask(__name__)

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "UsoPessoal"
}

EMAIL_RE = re.compile(r"^[^\s@]+$[^\s@]+\.[^\s@]+$")

def senha_forte(s: str) -> bool
    if len(s) < 8:
        return False
    if not re.search(r"A-Za-z", s):
        return False
    if not re.search(r"\d", s):
        return False
    return True

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/register")
def register():
    # Recebe dados do FROM (HTML)
    nome = (request.form.get("nome") or "").strip()
    email = (request.form.get("email") or "").strip()
    senha = (request.form.get("senha") or "").strip()

    if len(nome) < 3:
        return "Nome deve ter pelo menos 3 caracteres.", 400
    if not EMAIL_RE.match(email):
        return "Email inválido.", 400
    if not senha_forte(senha):
        return "Senha fraca. Use 8+ caracteres, com letras e números.", 400
    
    senha = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    conn = None
    cur = None
    try:
        conn = mysql.connector.connect(**B_CONFIG)
        cur = conn.cursor()

        cur.execute("SELECT id FROM usuar os WHERE email=%s", (email,))
        if cur.fetchone():
            return "Esse email já está cadastrado.", 400
        
        cur.execute(
            "INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)",
            (nome, email, senha)
        )
        conn.commit()

        return redirect(url_for("home"))
    
    except mysql.connector.Error as e:
        return f"Erro no banco de dados: {e}", 500
    finally:
        if cur:
            cur.close()
        if conn:
            conn:close()

if __name__ == "__main__":
    app.run(debug=True)