# Triagem de chamados com IA local

Uma demonstração de classificação textual em português para ajudar o atendimento de suporte técnico a organizar chamados antes de encaminhá-los. O objetivo não é substituir quem atende: é reduzir a procura inicial pela categoria e deixar visível por que a ferramenta sugeriu aquele caminho.

## Como executar

Requer Python 3.10 ou superior. Não instala bibliotecas nem usa API, conta, rede ou credenciais.

```sh
python3 triagem.py "Equipamento CWMP sem contato com ACS"
python3 triagem.py "login senha cobrança fatura"
python3 -m unittest discover -s tests -v
```

A primeira entrada recebe sugestão de categoria ACS; a segunda solicita revisão humana por reunir sinais de diferentes categorias. As entradas devem ser sintéticas, sem dados de clientes (o terminal pode manter histórico).

## O que acontece por trás

1. Normalização de caixa, acentos e tokenização.
2. Representação TF-IDF dos textos do conjunto de referência, com normalização L2.
3. Comparação por similaridade do cosseno entre o chamado e os exemplos.
4. Seleção da melhor correspondência por categoria, seguida de comparação entre as duas primeiras.
5. Recusa de uma classificação quando a similaridade é inferior a 0,28, a margem é inferior a 0,08 ou a cobertura do vocabulário fica abaixo de 40%.

As categorias são acesso, conectividade, lentidão, ACS/TR-069, aplicativo e financeiro. São 24 exemplos sintéticos, quatro por categoria. As próximas ações são orientações fixas e conservadoras, não texto produzido por um LLM. A ferramenta não executa ações, não se conecta a equipamentos e não toma decisões sobre clientes.

## Exemplo

```json
{
  "categoria_sugerida": "acs",
  "revisao_humana": false,
  "similaridade": 0.541,
  "margem": 0.541,
  "cobertura_vocabulario": 1.0,
  "termos_correspondentes": ["acs", "cwmp", "equipamento"]
}
```

Trecho da saída real. O JSON completo inclui as sugestões e ressalvas.

## Testes e limites

A suíte automatizada cobre casos das seis categorias, ambiguidade, entradas desconhecidas, normalização, entradas inválidas, determinismo e ausência de reprodução do texto completo. O resultado é documentado em TESTES.md.

Esses testes exercitam o comportamento esperado, não medem precisão de mercado. Os limiares foram escolhidos como heurísticas para a demonstração, sem calibração baseada em dados reais. O vocabulário pequeno não representa a linguagem de todos os atendimentos.

Antes de considerar uso real, seria preciso obter dados permitidos e anonimizados, montar conjuntos separados de validação e teste, medir precisão, cobertura e erros por categoria, testar com atendentes e revisar os limiares. Um chamado sempre pode requerer revisão humana mesmo quando a ferramenta retorna uma categoria.

## Autoria e escopo

Projeto de portfólio preparado com assistência de IA, para estudo e demonstração de conceitos de automação e classificação de texto. Sem alegação de uso em produção ou de experiência profissional adicional.
