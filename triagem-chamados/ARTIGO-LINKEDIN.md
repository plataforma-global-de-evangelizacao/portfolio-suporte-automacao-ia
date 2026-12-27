# Uma IA de suporte precisa saber quando não responder

Quem atende chamados sabe que nem sempre a primeira mensagem explica de fato o problema. Um cliente fala que o sistema não funciona, outro diz que a internet está lenta, e às vezes a descrição mistura dois problemas completamente diferentes.

A partir desse cenário, preparei um projeto de portfólio com apoio de IA: uma ferramenta de triagem de chamados em Python que roda localmente.

Ela não precisa de uma API para funcionar. Utiliza TF-IDF e similaridade do cosseno para comparar a descrição recebida com exemplos de seis categorias: acesso, conectividade, lentidão, ACS/TR-069, aplicativo e financeiro.

Um detalhe que considero importante é que o programa não tenta classificar tudo a qualquer custo. Quando não encontra uma correspondência suficientemente clara, ou quando duas categorias ficam próximas, ele pede revisão humana.

Por exemplo, se a descrição fala de um equipamento que perdeu contato com o ACS, a ferramenta sugere encaminhar o chamado para essa categoria e apresenta os termos que influenciaram a escolha. Se a descrição mistura senha, login, cobrança e fatura, ela pode reconhecer a ambiguidade e deixar a avaliação com o atendente.

A base inicial é pequena e inteiramente sintética. Os testes automatizados passaram, mas isso não significa que a ferramenta esteja pronta para uso em produção nem que a similaridade corresponda à probabilidade de acerto.

Para mim, o interessante desse protótipo é justamente pensar onde faz sentido automatizar e onde a decisão precisa continuar com uma pessoa. Uma triagem que parece funcionar bem em exemplos simples ainda precisa ser avaliada com casos reais, de forma responsável.

O código, os exemplos e os testes estão reunidos no repositório do projeto.

#Python #InteligenciaArtificial #SuporteTecnico #Automacao
