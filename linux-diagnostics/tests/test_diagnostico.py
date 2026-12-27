import contextlib
import io
import json
import unittest
from unittest.mock import patch

import diagnostico as d


class TestDiagnostico(unittest.TestCase):
    def test_memoria_converte_kib(self):
        self.assertEqual(d.ler_memoria("MemTotal: 1000 kB\nMemAvailable: 250 kB"),
                         {"total_bytes": 1024000, "disponivel_bytes": 256000,
                          "uso_estimado_pct": 75.0})

    def test_memoria_ausente_nao_inventa(self):
        with self.assertRaises(KeyError):
            d.ler_memoria("MemTotal: 1000 kB\nMemFree: 250 kB")

    def test_memoria_unidade_errada(self):
        with self.assertRaises(ValueError):
            d.ler_memoria("MemTotal: 1000 MB\nMemAvailable: 250 kB")

    def test_memoria_total_zero(self):
        with self.assertRaises(ValueError):
            d.ler_memoria("MemTotal: 0 kB\nMemAvailable: 0 kB")

    def test_memoria_disponivel_invalida(self):
        with self.assertRaises(ValueError):
            d.ler_memoria("MemTotal: 10 kB\nMemAvailable: 11 kB")

    def test_uptime(self):
        self.assertEqual(d.ler_uptime("123.9 42.0"), 123)
        self.assertEqual(d.ler_uptime("0.0 0.0"), 0)

    def test_uptime_invalido(self):
        for valor in ("-1", "NaN", "inf"):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                d.ler_uptime(valor)

    def test_falha_parcial_nao_aborta_nem_vaza(self):
        def falha():
            raise OSError("caminho pessoal fictício")
        r = d.coletar({"cpu": falha, "uptime_segundos": lambda: 0})
        self.assertEqual(r["indisponiveis"], ["cpu"])
        self.assertIsNone(r["metricas"]["cpu"])
        self.assertEqual(r["metricas"]["uptime_segundos"], 0)
        self.assertNotIn("pessoal", json.dumps(r))

    def test_markdown_informa_zero_e_indisponivel(self):
        texto = d.markdown({"metricas": {"uptime_segundos": 0}, "indisponiveis": ["cpu"]})
        self.assertIn("| Tempo em funcionamento | 0 s |", texto)
        self.assertIn("| CPU | Indisponível |", texto)
        self.assertIn("Coleta parcial: cpu", texto)

    @patch("diagnostico.coletar", return_value={"versao_esquema": 1, "metricas": {}, "indisponiveis": ["cpu"]})
    def test_cli_json_estrito(self, _):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            self.assertEqual(d.main(["--format", "json", "--strict"]), 2)
        self.assertEqual(json.loads(saida.getvalue())["indisponiveis"], ["cpu"])

    @patch("diagnostico.coletar", return_value={"versao_esquema": 1, "metricas": {}, "indisponiveis": ["cpu"]})
    def test_cli_parcial_nao_estrito(self, _):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(d.main([]), 0)


if __name__ == "__main__":
    unittest.main()
