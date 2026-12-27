# O que vale automatizar no início de um chamado Linux?

Quando chega um chamado de desempenho, uma das primeiras perguntas é simples: o que a máquina está mostrando agora?

Nem sempre precisamos começar instalando ferramentas pesadas. Às vezes, conhecer a carga do sistema, a memória disponível, o espaço no disco e há quanto tempo a máquina está ligada já ajuda a organizar o próximo passo.

Pensando nessa rotina de suporte, comecei um projeto de portfólio com assistência de IA: uma ferramenta local em Python, com um pequeno script Shell, que reúne esses quatro indicadores e gera um relatório em JSON ou Markdown.

Escolhi não exigir privilégios administrativos. A ferramenta não modifica o sistema, não faz chamadas de rede e não coleta endereços IP, nomes de usuários ou logs. Se uma informação não estiver disponível, ela informa isso em vez de inventar um valor.

O JSON facilita o uso em outros programas; o Markdown pode ser anexado a uma documentação técnica. Outro detalhe importante: carga média não é porcentagem de CPU, e memória disponível não é a mesma coisa que memória livre. Em contêineres, os valores também precisam de contexto.

A intenção não é resolver qualquer incidente com um comando. É diminuir o trabalho repetitivo e reunir informações úteis para que a investigação humana comece com mais contexto.

O código e os testes fazem parte do projeto. Vale conferir a documentação antes de utilizar e revisar os relatórios de máquinas reais antes de compartilhá-los.

#Linux #Python #ShellScript #Automação #SuporteTécnico
