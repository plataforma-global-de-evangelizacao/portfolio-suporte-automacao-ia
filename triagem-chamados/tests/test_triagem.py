import unittest
from triagem import Triagem, tokens

class TestTriagem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = Triagem()

    def test_seis_categorias(self):
        casos = [
            ("Login bloqueado, preciso recuperar senha", "acesso"),
            ("Conexão intermitente e internet caiu", "conectividade"),
            ("Lentidão, sistema demora para responder", "lentidao"),
            ("Equipamento CWMP sem contato com ACS", "acs"),
            ("Aplicativo apresentou erro após atualização", "aplicativo"),
            ("Cobrança duplicada na fatura", "financeiro"),
        ]
        for texto, cat in casos:
            with self.subTest(texto=texto):
                r = self.t.analisar(texto)
                self.assertEqual(cat, r["categoria_sugerida"])
                self.assertFalse(r["revisao_humana"])

    def test_fora_do_dominio(self):
        self.assertTrue(self.t.analisar("girassol oceano baleia vulcão")["revisao_humana"])

    def test_ambiguo(self):
        r = self.t.analisar("login senha cobrança fatura")
        self.assertTrue(r["revisao_humana"])
        self.assertIsNone(r["categoria_sugerida"])

    def test_normalizacao(self):
        self.assertEqual(tokens("CONEXÃO"), ["conexao"])

    def test_entrada_vazia(self):
        for texto in ("", "   ", None):
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    self.t.analisar(texto)

    def test_limite(self):
        with self.assertRaises(ValueError):
            self.t.analisar("x"*4001)

    def test_determinismo(self):
        texto = "CWMP sem contato ACS"
        self.assertEqual(self.t.analisar(texto), self.t.analisar(texto))

    def test_nao_ecoa_texto(self):
        r = self.t.analisar("ACS equipamento segredo-inventado-xyzy")
        self.assertNotIn("segredo-inventado-xyzy", str(r))

if __name__ == "__main__":
    unittest.main()
