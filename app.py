"""Login didático com SQLite em memória e dados fictícios."""
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


def derivar(senha, sal):
    return hashlib.scrypt(senha.encode(), salt=sal, n=2**14, r=8, p=1)


def laboratorio():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    sal = secrets.token_bytes(16)
    banco.execute("INSERT INTO contas VALUES (?, ?, ?)",
                  ("D'Ávila", sal, derivar("exemplo-local", sal)))
    return banco


def autenticar(banco, nome, senha):
    linha = banco.execute(
        "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
    ).fetchone()
    sal, esperado = linha if linha else (bytes(16), bytes(64))
    confere = hmac.compare_digest(derivar(senha, sal), esperado)
    return linha is not None and confere


if __name__ == "__main__":
    with closing(laboratorio()) as db:
        print("Login fictício aprovado:", autenticar(db, "D'Ávila", "exemplo-local"))
