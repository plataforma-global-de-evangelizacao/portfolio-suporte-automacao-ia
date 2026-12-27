# Portfólio: suporte, automação e IA aplicada

Projetos demonstrativos de Marcos Lucas Pereira, preparados com assistência de IA, voltados a problemas práticos de suporte técnico. Não representam experiência adicional em produção.

| Projeto | O que demonstra | Testes locais |
|---|---|---|
| [Diagnóstico Linux](linux-diagnostics/) | Python e Shell, indicadores locais e relatórios JSON/Markdown | 11 testes unitários |
| [Triagem de chamados](triagem-chamados/) | Classificação textual TF-IDF, categorias de suporte e revisão humana | 8 testes unitários |

Ambos funcionam com Python 3.10+, sem dependências externas nem serviços de IA pagos. O diagnóstico requer Linux. Consulte os READMEs de cada pasta para instruções e limites; exemplos são fictícios. Os 19 testes passaram localmente; isso não comprova eficácia em produção.

```sh
cd linux-diagnostics
python3 -m unittest discover -s tests -v
cd ../triagem-chamados
python3 -m unittest discover -s tests -v
```
