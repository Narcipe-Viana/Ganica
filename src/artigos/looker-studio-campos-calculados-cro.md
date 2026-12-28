---
title: "Looker Studio para CRO: campos calculados que mostram o que o relatório do GA4 esconde"
seo_title: "Looker Studio: campos calculados com GA4 para CRO"
og_title: "Campos calculados no Looker Studio: região e faixa de horário com dados do GA4"
description: "Campos calculados no Looker Studio com GA4: como agrupar estados em regiões, sessões em faixas de horário e calcular a taxa de conversão sem errar a conta."
twitter_description: "Estado por estado e hora por hora, o relatório do GA4 vira uma lista que ninguém lê. Com dois campos calculados no Looker Studio, a loja passa a ver região e faixa de horário, conferido na documentação oficial em dezembro de 2026."
slug: looker-studio-campos-calculados-cro
date: '2026-12-01'
hora: "07:20"
updated: '2026-12-01'
rascunho: false
breadcrumb: Campos calculados no Looker Studio
secao: E-commerce
card_kicker: "Técnico · Looker Studio"
tema: mensuracao
card_destaque: "Região e faixa de horário em 2 campos"
card_titulo: "Looker Studio para CRO: campos calculados que mostram o que o relatório do GA4 esconde."
card_resumo: "Como transformar a lista de estados e as 24 horas do GA4 em região e faixa de horário com campos calculados, e como calcular a taxa de conversão sem somar o que não se soma."
tags_artigo:
  - Looker Studio
  - Data Studio
  - GA4
  - campos calculados
  - dashboard de CRO
keywords:
  - campos calculados Looker Studio
  - Looker Studio GA4
  - CASE WHEN Looker Studio
  - taxa de conversão Looker Studio
  - dashboard de CRO
sobre:
  - Visualização de dados
  - Google Analytics 4
  - Otimização de conversão (CRO)
imagem_og: ''
resposta_curta: "Campos calculados no Looker Studio são fórmulas que criam um campo novo a partir dos dados do GA4. Para CRO, os mais úteis agrupam estados em regiões e as 24 horas em faixas de horário, com a função CASE, e calculam a taxa de conversão dividindo uma métrica pela outra, sem somar métricas que o GA4 já entrega somadas."
deck: "O relatório padrão do GA4 mostra cada estado e cada hora numa linha, e a decisão da loja quase nunca é tomada nesse nível. Este guia mostra como criar os campos calculados que agrupam região e faixa de horário, onde criar cada um e os erros de conta que o Looker Studio não perdoa, conferido na documentação oficial."
resumo:
  - "Um campo calculado é uma **fórmula que cria um campo novo** a partir de outros. Criado na fonte de dados, serve para todos os relatórios que usam aquela fonte; criado no gráfico, só existe naquele gráfico."
  - "Com a função **CASE**, a loja agrupa as 24 horas do GA4 em **faixas de horário** e os estados em **regiões do Brasil**, o que transforma listas longas em poucas linhas comparáveis."
  - "Segundo a documentação do GA4, a dimensão Hora segue o **fuso horário da propriedade** e a dimensão Região vem do **endereço IP** do visitante: os dois detalhes mudam a leitura."
  - "As métricas do GA4 chegam **já agregadas**: segundo a documentação, uma fórmula como SUM(Sessions) dá erro. A taxa de conversão se escreve dividindo uma métrica pela outra."
  - "Painéis com muitos gráficos esbarram nas **cotas da API do GA4**, de **200 mil tokens por dia** numa propriedade padrão; extrair os dados ou usar o BigQuery reduz o problema."
faq:
  - pergunta: "Looker Studio e Data Studio são a mesma ferramenta?"
    resposta: "Sim. Segundo o blog do Google Cloud, em abril de 2026 o Google voltou a chamar o Looker Studio de Data Studio, e, segundo o anúncio, os relatórios e fontes de dados existentes passam para a nova versão sem ação do usuário. A versão individual continua gratuita."
  - pergunta: "Campo calculado no Looker Studio altera os dados do GA4?"
    resposta: "Não. O campo calculado existe só no Looker Studio, na fonte de dados ou no gráfico em que foi criado. O GA4 continua coletando e guardando os dados do mesmo jeito, e a fórmula pode ser apagada ou refeita sem efeito na coleta."
  - pergunta: "Dá para usar campo calculado num painel que junta GA4 com outra fonte?"
    resposta: "Sim, mas só no gráfico. Segundo a documentação do Looker Studio, um campo calculado criado na fonte de dados não pode ser usado com dados combinados, enquanto o campo criado no gráfico funciona com eles."
  - pergunta: "Por que o total da tabela aparece vazio depois que filtrei por um campo calculado?"
    resposta: "É um comportamento descrito na documentação do conector do Google Analytics: quando a condição de um filtro usa um campo calculado, o total geral pode aparecer como nulo. A recomendação da Ganica é usar o campo calculado como dimensão da tabela em vez de filtro, para que cada linha mostre o total do grupo."
fontes: "Experiência da Ganica em projeto de e-commerce com campos calculados no Looker Studio a partir do GA4 (sem identificação da empresa). Documentação oficial consultada em dezembro de 2026: blog do Google Cloud (Data Studio returns as new home for Data Cloud assets, 10/04/2026); documentação do Data Studio, antigo Looker Studio (About calculated fields, Add, edit, and troubleshoot calculated fields, Edit fields in your reports, CASE, CAST, Create a custom bin, Create a custom group, Connect to Google Analytics, Troubleshooting guide); documentação da Google Analytics Data API (API Dimensions & Metrics, Limits and quotas, Managing quota for Google Analytics Data API, fev/2023); Central de Ajuda do Google Analytics ([GA4] About data thresholds). Ferramentas e limites mudam com frequência."
fontes_urls:
  - "Data Studio returns as new home for Data Cloud assets (blog do Google Cloud) | https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio"
  - "About calculated fields, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/about-calculated-fields"
  - "Add, edit, and troubleshoot calculated fields, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/add-edit-and-troubleshoot-calculated-fields"
  - "Edit fields in your reports, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/edit-fields-in-your-reports"
  - "CASE, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/case-searched"
  - "CAST, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/cast"
  - "Create a custom bin, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/create-a-custom-bin"
  - "Create a custom group, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/create-a-custom-group"
  - "Connect to Google Analytics, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/connect-to-google-analytics"
  - "Troubleshooting guide, documentação do Data Studio (Google Cloud) | https://docs.cloud.google.com/data-studio/troubleshooting-guide"
  - "API Dimensions & Metrics, Google Analytics Data API (Google for Developers) | https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema"
  - "Limits and quotas, Google Analytics Data API (Google for Developers) | https://developers.google.com/analytics/devguides/reporting/data/v1/quotas"
  - "Managing quota for Google Analytics Data API (Google for Developers) | https://developers.google.com/analytics/blog/2023/data-api-quota-management"
  - "[GA4] About data thresholds, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/9383630"
cta_titulo: "O seu painel mostra a média ou mostra onde a loja perde venda?"
cta_texto: "Um diagnóstico de CRO começa conferindo se o dado do GA4 é confiável e monta os recortes que respondem às perguntas da sua operação: região, horário, dispositivo e etapa do funil."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics (GTM, GA4, PostHog, BigQuery, Looker Studio) e auditoria comportamental. Um painel só vale a pena quando cada gráfico responde a uma decisão que alguém vai tomar."
---

## Por que o relatório padrão do GA4 esconde o que importa para o CRO?

O relatório padrão do GA4 esconde o que importa para o CRO porque mostra os dados no nível em que foram coletados, e não no nível em que a loja decide. GA4 (Google Analytics 4) é a ferramenta gratuita do Google que mede visitas e compras da loja. CRO (otimização da taxa de conversão) é o trabalho de fazer mais visitantes virarem compradores. O GA4 entrega uma linha por estado e uma linha por hora do dia, e os campos calculados no Looker Studio agrupam essas linhas. A recomendação da Ganica é olhar esses dados no nível em que a decisão é tomada: atendimento e mídia costumam ser ajustados por período do dia, e prazo, frete e oferta muitas vezes por região.

Quando a lista é longa, o olho vai para as primeiras linhas e o resto vira ruído. É aí que entram os campos calculados no Looker Studio, a ferramenta gratuita de painéis do Google (desde abril de 2026, de novo chamada Data Studio). Com eles, a mesma informação do GA4 aparece agrupada do jeito que a operação pensa: Sul contra Nordeste, manhã contra madrugada.

Segundo o [blog do Google Cloud](https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio), em abril de 2026 o Looker Studio voltou a se chamar Data Studio; este guia usa o nome antigo porque é o que a maioria ainda procura.

## O que é um campo calculado no Looker Studio e onde criar?

Um campo calculado no Looker Studio é uma fórmula que cria um campo novo a partir de outros campos da fonte de dados. Ele pode ser criado em dois lugares, e a escolha muda quem pode usar o campo depois. Fonte de dados é a conexão do Looker Studio com a propriedade do GA4. Nela, dimensão é o campo que descreve (estado, hora, dispositivo) e métrica é o campo que conta (sessões, compras).

Segundo a [documentação do Looker Studio sobre campos calculados](https://docs.cloud.google.com/data-studio/about-calculated-fields), o campo criado na fonte de dados fica disponível em todos os relatórios que usam aquela fonte, mas só quem tem permissão de edição da fonte pode criá-lo, e ele não funciona com dados combinados (gráficos que juntam mais de uma fonte). O campo criado no gráfico só existe naquele gráfico, não pode ser usado na fórmula de outro campo calculado do gráfico e depende da opção "Edição dos campos nos relatórios" estar ligada na fonte. Segundo a [página sobre edição de campos](https://docs.cloud.google.com/data-studio/edit-fields-in-your-reports), essa opção já vem ligada nas fontes de dados novas.

| Onde criar | Quando usar |
|---|---|
| Na fonte de dados | Campos que vários gráficos e relatórios vão usar, como região e faixa de horário |
| No gráfico | Testes rápidos e painéis que juntam o GA4 com outra fonte (dados combinados) |

*Regras de cada local: documentação do Data Studio (antigo Looker Studio), consultada em dezembro de 2026. Uso sugerido: recomendação da Ganica.*

Na fonte de dados, o caminho é editar a fonte, clicar em "Adicionar um campo", escolher "Adicionar campo calculado", dar um nome, escrever a fórmula e salvar. No gráfico, selecione o gráfico, clique em "Adicionar dimensão" ou "Adicionar métrica" e depois em "Adicionar campo".

A recomendação da Ganica é criar na fonte de dados os campos que viram padrão da empresa. Assim, a faixa de horário tem a mesma definição em todos os painéis, e ninguém discute número porque cada um montou a sua versão.

## Como classificar as sessões por faixa de horário?

Para classificar as sessões por faixa de horário, a loja cria um campo calculado com a função CASE sobre a dimensão Hora do GA4. CASE é uma função que testa condições em ordem e devolve um resultado para a primeira que for verdadeira, como uma sequência de "se isso, então aquilo".

Segundo a [documentação da API de dados do GA4](https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema), a dimensão Hora vai de 0 a 23 e segue o fuso horário da propriedade. Por isso, o primeiro passo é conferir, no administrador do GA4, se a propriedade está no fuso de Brasília. Uma propriedade em outro fuso desloca todas as faixas, e a "madrugada" do painel deixa de ser a madrugada do cliente. Mesmo com a propriedade no horário de Brasília, o Brasil tem mais de um fuso: em loja com venda forte em estados de outro fuso, a faixa de horário é uma aproximação.

Um exemplo de fórmula, com faixas que cada loja deve ajustar à própria operação. Os nomes dos campos (Hour, Region, Sessions) são os do exemplo: use os nomes exatamente como aparecem na sua fonte de dados. Ela começa com `CASE`, tem uma linha por faixa e termina com `END`:

| Linha da fórmula | Faixa que ela cria |
|---|---|
| `WHEN CAST(Hour AS NUMBER) < 6 THEN "Madrugada"` | 0h a 5h |
| `WHEN CAST(Hour AS NUMBER) < 12 THEN "Manhã"` | 6h a 11h |
| `WHEN CAST(Hour AS NUMBER) < 18 THEN "Tarde"` | 12h a 17h |
| `ELSE "Noite"` | 18h a 23h |

*Exemplo da Ganica; as faixas são uma escolha da loja, não um padrão do GA4.*

![Campos calculados no Looker Studio: a função CASE agrupa as 24 horas do GA4 em madrugada, manhã, tarde e noite](/assets/img/estudos/looker-studio/campos-calculados-looker-studio-faixa-de-horario.webp "Quatro faixas no lugar de 24 linhas. Imagem: Ganica.")

Segundo a [documentação da função CASE](https://docs.cloud.google.com/data-studio/case-searched), as condições são avaliadas em ordem e a primeira verdadeira vence, por isso a fórmula só precisa do limite de cima de cada faixa. A função [CAST](https://docs.cloud.google.com/data-studio/cast) converte texto em número. Antes de usar, confira no painel de campos o tipo da Hora na sua fonte de dados. Se for texto, use o CAST como na tabela; se for número, compare direto, sem o CAST. Se aparecer como tipo de data e hora, a documentação do CAST não prevê a conversão desse tipo para número: mude o tipo do campo para Texto ou Número no painel de campos, quando a fonte permitir, e teste a fórmula numa tabela com as 24 horas antes de usar.

Se a Hora for numérica na sua fonte, há um atalho sem fórmula. Segundo a [documentação do agrupamento personalizado](https://docs.cloud.google.com/data-studio/create-a-custom-bin), o Looker Studio agrupa uma dimensão numérica em intervalos, com até 195 grupos por campo. Para faixas com nomes próprios, como "horário comercial", o CASE é mais claro.

## Como agrupar os estados do GA4 em regiões do Brasil?

Para agrupar os estados em regiões, a loja cria outro campo calculado com CASE sobre a dimensão Região do GA4, listando os estados de cada região com o operador IN, que testa se o valor está numa lista. Segundo a [documentação da API de dados do GA4](https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema), essa dimensão indica a região geográfica de onde veio a atividade, calculada a partir do endereço IP do visitante.

O cuidado que mais derruba esse campo é o nome do estado. A fórmula só funciona se o texto for idêntico ao que o GA4 entrega, com acento, idioma e prefixo exatamente iguais (o GA4 pode trazer o nome em inglês, sem acento ou com um prefixo antes do nome do estado). Por isso, antes de escrever a fórmula, monte uma tabela simples com a dimensão Região, copie os nomes de lá e só depois escreva as linhas, como no exemplo abaixo, em que os nomes dos estados são ilustrativos:

| Linha da fórmula | Região que ela cria |
|---|---|
| `WHEN Region IN ("Rio Grande do Sul", "Santa Catarina", "Parana") THEN "Sul"` | Sul |
| `WHEN Region IN ("Sao Paulo", "Rio de Janeiro", "Minas Gerais", "Espirito Santo") THEN "Sudeste"` | Sudeste |
| `ELSE "Outras regiões ou não identificado"` | Tudo o que não casou com as listas |

*Exemplo ilustrativo da Ganica: copie os nomes exatamente como aparecem na sua propriedade do GA4.*

Repita a linha para Norte, Nordeste e Centro-Oeste, com os estados de cada região. O `ELSE` final pega tudo o que não casou com nenhuma lista, inclusive estado escrito diferente e visita de fora do país. Na leitura da Ganica, esse grupo é o teste de qualidade do campo: se ele estiver grande, algum nome ficou errado na fórmula.

Há também um caminho sem fórmula. Segundo a [documentação do grupo personalizado](https://docs.cloud.google.com/data-studio/create-a-custom-group), o campo do tipo Grupo junta valores de uma dimensão em grupos com nome, sem escrever CASE, e tem a opção de reunir os valores restantes num grupo próprio, com até 195 grupos por campo. Para quem não quer manter fórmula, ele resolve as regiões; o CASE continua útil quando a regra precisa de mais de uma condição.

Agrupada por região, a taxa de conversão passa a conversar com decisões reais da loja, como prazo de entrega e frete. O [guia de Natal e Ano Novo](/como-vender-mais-natal-ano-novo-ecommerce.html) mostra por que publicar a data limite por região pesa no fim do ano.

## Como calcular a taxa de conversão sem errar a conta?

A taxa de conversão certa no Looker Studio é a divisão de uma métrica pela outra, feita sobre os totais de cada grupo, e nunca a média de taxas já calculadas. Com o GA4, as métricas chegam já agregadas, ou seja, já somadas pelo próprio GA4.

Segundo a [página de erros de campos calculados](https://docs.cloud.google.com/data-studio/add-edit-and-troubleshoot-calculated-fields), não é possível aplicar uma função de agregação a uma métrica já agregada, o que inclui a maior parte das métricas do Google Analytics: uma fórmula como `SUM(Sessions)` dá erro. A taxa de compras por sessão se escreve dividindo as métricas direto, como `Ecommerce purchases / Sessions`, com os nomes dos campos como aparecem na sua fonte de dados. Como uma sessão pode ter mais de uma compra, essa conta mostra compras por sessão, não a porcentagem de sessões com compra. A mesma página avisa que não se pode misturar dimensões e métricas nos argumentos de uma função, e o CAST não funciona em campos agregados.

Com essa fórmula, cada faixa de horário ou região mostra a própria taxa, calculada sobre o total daquele grupo. Dois outros cuidados aparecem na [documentação do conector do Google Analytics](https://docs.cloud.google.com/data-studio/connect-to-google-analytics): quando um filtro usa um campo calculado, um grupo ou um agrupamento, o total geral da tabela pode aparecer vazio, e as credenciais da fonte definem quem enxerga os dados. A recomendação da Ganica é usar o campo calculado como dimensão da tabela, e não como filtro: cada linha mostra o total do grupo. Antes de apresentar qualquer número, confira a soma das linhas contra o total do GA4 no mesmo período.

Antes de confiar em qualquer taxa, vale garantir que o evento de compra é contado uma vez só. A [auditoria de rastreamento](/auditoria-rastreamento-ga4-gtm-ecommerce.html) mostra como conferir o `purchase` contra a base de pedidos.

## O que fizemos num projeto real com campos calculados?

Num projeto de e-commerce em que atuamos, criamos campos calculados no Looker Studio para mapear região e classificar as sessões por faixa de horário a partir do GA4. É o mesmo tipo de campo que este guia ensina a montar.

Na leitura da Ganica, o ganho desse tipo de campo não está na fórmula, que é simples. Está na pergunta que vem antes: qual decisão o recorte vai apoiar. Em qualquer loja, a faixa de horário faz sentido quando alguém pode agir sobre ela, como ajustar o atendimento ou a programação da mídia. Região faz sentido quando frete, prazo ou oferta podem mudar por região.

## Por que o painel do GA4 dá erro de cota e como evitar?

O painel dá erro de cota porque cada gráfico ligado ao GA4 faz pedidos à API de dados do Google Analytics (o canal pelo qual o Looker Studio busca os números no GA4), e cada propriedade tem um limite de uso por dia e por hora. Segundo a [documentação de limites da API](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas), uma propriedade padrão tem estes limites principais:

| Limite da propriedade padrão | Valor |
|---|---|
| Tokens por propriedade por dia | 200.000 |
| Tokens por propriedade por hora | 40.000 |
| Tokens por projeto, por propriedade, por hora | 14.000 |
| Pedidos ao mesmo tempo por propriedade | 10 |

*Fonte: Google Analytics Data API, Limits and quotas, consultada em dezembro de 2026. No Analytics 360, os limites são maiores.*

Token é a unidade de consumo da API, e pedidos mais pesados gastam mais. Segundo o [blog de desenvolvedores do Google Analytics](https://developers.google.com/analytics/blog/2023/data-api-quota-management), trocar um período de 28 para 365 dias pode consumir o triplo de tokens, e aumentos acima do limite padrão não estão disponíveis. Entre as saídas listadas no [guia de solução de problemas do Looker Studio](https://docs.cloud.google.com/data-studio/troubleshooting-guide) estão usar as credenciais do proprietário, reduzir o número de gráficos por página, extrair os dados do GA4 e exportar o Analytics para o BigQuery, o banco de dados do Google Cloud que recebe a exportação do GA4. O [guia de integração com o BigQuery](/integrar-posthog-bigquery-ecommerce.html) mostra esse último caminho.

## Passo a passo para montar o painel de CRO com campos calculados

A recomendação da Ganica é seguir esta ordem, da pergunta para a fórmula:

1. **Escreva as decisões** que o painel vai apoiar, uma por gráfico. Sem decisão, o gráfico não entra.
2. **Audite o rastreamento** do GA4 antes de montar qualquer coisa, começando pelo evento de compra.
3. **Confira o fuso horário** da propriedade do GA4.
4. **Liste os valores reais** de Hora e Região numa tabela, para copiar os nomes exatos.
5. **Crie os campos de faixa de horário e de região na fonte de dados**, com um grupo "não identificado" no `ELSE`.
6. **Escreva as taxas como divisão de métricas**, sem `SUM` sobre métricas do GA4.
7. **Confira os totais** num gráfico sem filtro e compare com o relatório do GA4 no mesmo período. Diferença grande indica erro no campo.
8. **Limite os gráficos por página** e, se o painel crescer, extraia os dados ou leve o GA4 para o BigQuery.

Se a quebra aparecer numa etapa do funil e não na média, o [estudo sobre funil por dispositivo](/conversao-checkout-mobile-funil-por-dispositivo.html) mostra como segmentar etapa por etapa. Esse cruzamento faz parte do que um [diagnóstico de CRO](/#diagnostico) entrega. Painel bom não corrige a loja sozinho; para a parte das correções, existe a [consultoria de e-commerce](/consultoria-de-ecommerce/).

## O que ainda não sabemos

A documentação consultada não explica como uma sessão que atravessa duas horas é distribuída entre elas quando se cruza a métrica Sessões com a dimensão Hora. Para fechar números por hora com precisão, a exportação do GA4 para o BigQuery, que traz cada evento com seu horário, é o caminho mais seguro.

A localização por IP também tem limites que a documentação do GA4 não quantifica: redes móveis, VPN e provedores podem atribuir a visita a outro estado. Na leitura da Ganica, região serve para comparar grupos grandes, não para afirmar onde está cada cliente. O painel recebe só o nome da região calculado pelo GA4, não o endereço IP, então o campo mostra um dado agregado que não identifica o visitante e não leva o IP para o Looker Studio. Além disso, segundo a [Central de Ajuda do Google Analytics](https://support.google.com/analytics/answer/9383630), o GA4 pode reter dados de relatórios e explorações quando há poucos usuários ou eventos num período curto. Na leitura da Ganica, cortes muito finos, como região e hora juntos em poucos dias, merecem o mesmo cuidado: se o painel mostrar linhas faltando ou números diferentes do GA4, amplie o período antes de concluir.

Este guia reúne um caso e a documentação oficial. Ele não mede ganho de conversão, e limites e nomes da ferramenta mudam com frequência.
