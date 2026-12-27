# Diagnóstico Linux

Uma CLI pequena para coletar os indicadores básicos de uma máquina Linux e entregar um relatório que possa ser lido por alguém do suporte ou consumido por outro programa.

## Por que existe?

No início de um chamado, é comum precisar saber se há memória disponível, espaço em disco e carga elevada. A ideia aqui é padronizar essa primeira coleta sem instalar um agente, pedir `sudo` ou fazer alterações no sistema.

## Requisitos

- Linux com `/proc` disponível;
- Python 3.10 ou superior;
- Nenhuma dependência externa.

## Uso

```sh
python3 diagnostico.py
python3 diagnostico.py --format json
sh diagnostico.sh --format markdown
sh diagnostico.sh --format json --strict > relatorio.json
python3 diagnostico.py > relatorio.md
```

O programa escreve na saída padrão. A criação de arquivos ocorre apenas se o operador redirecionar a saída. O modo normal entrega o que conseguir coletar; `--strict` retorna 2 se algum indicador estiver indisponível. Uma falha em um indicador não impede a coleta dos demais.

| Indicador | Origem | Observação |
|---|---|---|
| Carga média e CPUs lógicas | `os.getloadavg`, `os.cpu_count` | Carga média não equivale a porcentagem de CPU |
| Memória disponível | `/proc/meminfo` | Uso estimado: MemTotal menos MemAvailable |
| Disco raiz | `shutil.disk_usage("/")` | Não inventaria outros volumes; o espaço livre pode diferir de total menos usado por causa de reservas do sistema |
| Uptime | `/proc/uptime` | Segundos inteiros |

Em contêineres e ambientes virtualizados, os indicadores podem refletir o hospedeiro, não os limites reais do contêiner. O programa é uma primeira fotografia, sem alertas automáticos, diagnóstico conclusivo ou correção de falhas. Não coleta hostname, usuário, IP, MAC, serial, variáveis de ambiente, processos, logs nem conteúdo de arquivos pessoais; não faz chamadas de rede. Mesmo métricas operacionais podem ser sensíveis: revise resultados reais antes de compartilhá-los.

## Testes

```sh
python3 -m unittest discover -s tests -v
sh -n diagnostico.sh
```

Os testes verificam cálculo de memória, ausência de métricas, valores inválidos, apresentação em Markdown, saída JSON e códigos de retorno. Os exemplos desta pasta usam dados fictícios identificados como tais.

## Autoria e escopo

Projeto de portfólio de Marcos Lucas Pereira, desenvolvido com assistência de IA. Foi criado para demonstrar automação, suporte técnico e documentação de uma ferramenta local; não representa experiência anterior em produção nem substitui a revisão humana dos relatórios.
