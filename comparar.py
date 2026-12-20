"""Experimento fechado. Um nome constante, sem entrada externa ou rede."""
import sqlite3
from contextlib import closing

from app import autenticar, laboratorio


def comparar():
    nome = "D'Ávila"
    with closing(laboratorio()) as banco:
        # Antipadrão isolado para mostrar o erro com um nome legítimo.
        # A consulta de demonstração não faz login nem busca senhas.
        try:
            banco.execute("SELECT nome FROM contas WHERE nome = '" + nome + "'")
        except sqlite3.OperationalError as erro:
            print("Antes | concatenação |", erro)
        else:
            raise AssertionError("A consulta de controle deveria falhar.")
        linha = banco.execute(
            "SELECT nome FROM contas WHERE nome = ?", (nome,)
        ).fetchone()
        if linha != (nome,):
            raise AssertionError("O nome não foi preservado.")
        print("Depois | parâmetro   | nome preservado:", linha[0])
        if not autenticar(banco, nome, "exemplo-local"):
            raise AssertionError("Falha no login de laboratório.")
        print("app.py | login válido confirmado")


if __name__ == "__main__":
    comparar()
