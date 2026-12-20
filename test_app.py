import unittest
from app import autenticar, laboratorio


class Login(unittest.TestCase):
    def setUp(self):
        self.db = laboratorio()
        self.addCleanup(self.db.close)

    def test_nome_com_apostrofo(self):
        self.assertTrue(autenticar(self.db, "D'Ávila", "exemplo-local"))

    def test_senha_errada(self):
        self.assertFalse(autenticar(self.db, "D'Ávila", "incorreta"))

    def test_conta_ausente(self):
        self.assertFalse(autenticar(self.db, "outra", "exemplo-local"))

    def test_campos_vazios(self):
        self.assertFalse(autenticar(self.db, "", ""))

    def test_consulta_separa_parametros(self):
        from unittest.mock import Mock
        db = Mock()
        db.execute.return_value.fetchone.return_value = None
        autenticar(db, "D'Ávila", "exemplo-local")
        db.execute.assert_called_once_with(
            "SELECT sal, resumo FROM contas WHERE nome = ?", ("D'Ávila",)
        )
