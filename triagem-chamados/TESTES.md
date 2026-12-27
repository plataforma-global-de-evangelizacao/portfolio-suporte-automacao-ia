# Evidência de execução

Testes executados com Python 3.12.16, base exclusivamente sintética.

```text
test_ambiguo (test_triagem.TestTriagem.test_ambiguo) ... ok
test_determinismo (test_triagem.TestTriagem.test_determinismo) ... ok
test_entrada_vazia (test_triagem.TestTriagem.test_entrada_vazia) ... ok
test_fora_do_dominio (test_triagem.TestTriagem.test_fora_do_dominio) ... ok
test_limite (test_triagem.TestTriagem.test_limite) ... ok
test_nao_ecoa_texto (test_triagem.TestTriagem.test_nao_ecoa_texto) ... ok
test_normalizacao (test_triagem.TestTriagem.test_normalizacao) ... ok
test_seis_categorias (test_triagem.TestTriagem.test_seis_categorias) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.002s

OK
```

## Demonstração

```json
{
  "categoria_sugerida": "acs",
  "revisao_humana": false,
  "motivos": [],
  "similaridade": 0.541,
  "margem": 0.541,
  "cobertura_vocabulario": 1.0,
  "termos_correspondentes": [
    "acs",
    "cwmp",
    "equipamento"
  ],
  "proximas_acoes": [
    "Confirmar se o equipamento consta no ACS e o horário do último contato conhecido.",
    "Consultar o registro autorizado do atendimento e encaminhar divergências ao responsável."
  ],
  "observacao": "Similaridade textual, não probabilidade. Sugestão para revisão, sem executar ações."
}
```
