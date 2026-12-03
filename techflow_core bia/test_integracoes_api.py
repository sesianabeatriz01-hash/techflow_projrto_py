
import unittest
from unittest.mock import patch

from integracoes_api import (
    consultar_cep,
    consultar_cotacao_dolar
)


class TestMonkeyTesting(unittest.TestCase):

    def test_cep_com_letras(self):
        resultado = consultar_cep("ABCDEF12")
        self.assertFalse(resultado["sucesso"])

    def test_cep_vazio(self):
        resultado = consultar_cep("")
        self.assertFalse(resultado["sucesso"])

    def test_cep_muito_curto(self):
        resultado = consultar_cep("123")
        self.assertFalse(resultado["sucesso"])

    def test_cep_muito_longo(self):
        resultado = consultar_cep("123456789")
        self.assertFalse(resultado["sucesso"])

    def test_cep_com_caracteres_especiais(self):
        resultado = consultar_cep("@#$%1234")
        self.assertFalse(resultado["sucesso"])

    def test_cep_tipo_invalido(self):
        resultado = consultar_cep(None)
        self.assertFalse(resultado["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cep_inexistente(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {"erro": True}
        }

        resultado = consultar_cep("99999999")
        self.assertFalse(resultado["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_falha_de_internet(self, mock_api):
        mock_api.return_value = {
            "sucesso": False,
            "mensagem": "Sem conexão"
        }

        resultado = consultar_cep("01001000")
        self.assertFalse(resultado["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_invalida(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {
                "USDBRL": {
                    "bid": "valor_invalido"
                }
            }
        }

        resultado = consultar_cotacao_dolar()
        self.assertFalse(resultado["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_ausente(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {}
        }

        resultado = consultar_cotacao_dolar()
        self.assertFalse(resultado["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_zero(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {
                "USDBRL": {"bid": "0"}
            }
        }

        resultado = consultar_cotacao_dolar()
        self.assertFalse(resultado["sucesso"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

import unittest
from unittest.mock import patch

from integracoes_api import (
    consultar_cep,
    consultar_cotacao_dolar
)


class TestMonkeyTesting(unittest.TestCase):

    def test_cep_com_letras(self):
        self.assertFalse(consultar_cep("ABCDEF12")["sucesso"])

    def test_cep_vazio(self):
        self.assertFalse(consultar_cep("")["sucesso"])

    def test_cep_curto(self):
        self.assertFalse(consultar_cep("123")["sucesso"])

    def test_cep_longo(self):
        self.assertFalse(consultar_cep("123456789")["sucesso"])

    def test_cep_invalido(self):
        self.assertFalse(consultar_cep(None)["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cep_inexistente(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {"erro": True}
        }
        self.assertFalse(consultar_cep("99999999")["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_falta_internet(self, mock_api):
        mock_api.return_value = {
            "sucesso": False,
            "mensagem": "Sem conexão"
        }
        self.assertFalse(consultar_cep("01001000")["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_invalida(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {"USDBRL": {"bid": "abc"}}
        }
        self.assertFalse(consultar_cotacao_dolar()["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_ausente(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {}
        }
        self.assertFalse(consultar_cotacao_dolar()["sucesso"])

    @patch("integracoes_api.requisicao_api")
    def test_cotacao_zero(self, mock_api):
        mock_api.return_value = {
            "sucesso": True,
            "dados": {"USDBRL": {"bid": "0"}}
        }
        self.assertFalse(consultar_cotacao_dolar()["sucesso"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
