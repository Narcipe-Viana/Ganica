---
title: "GA4 com mais \"ver carrinho\" que \"adicionar ao carrinho\" nem sempre é bug"
seo_title: "GA4 com mais view_cart que add_to_cart: bug ou não?"
og_title: "Mais gente vendo o carrinho do que colocando produto nele? O que o GA4 está contando"
description: "GA4 com mais view_cart que add_to_cart nem sempre é bug: veja como cookies do Safari, funil aberto e contagem de eventos explicam o número e como investigar."
twitter_description: "O GA4 mostra mais visualizações de carrinho do que adições ao carrinho. Antes de chamar o time de tecnologia, confira o que o relatório conta e o que o Safari apaga."
slug: ga4-ver-carrinho-maior-que-adicionar-ao-carrinho
date: '2026-12-21'
hora: "06:55"
updated: '2026-12-21'
rascunho: false
breadcrumb: Ver carrinho maior que adicionar
secao: E-commerce
card_kicker: "CRO · Dados"
tema: mensuracao
card_destaque: "Configuração antes de código"
card_titulo: "GA4 com mais \"ver carrinho\" que \"adicionar ao carrinho\" nem sempre é bug."
card_resumo: "Por que o funil do GA4 pode mostrar mais gente vendo o carrinho do que colocando produtos nele, e a ordem barata de investigação: primeiro o que o relatório conta, depois os cookies, por último o código."
tags_artigo:
  - GA4
  - funil de conversão
  - cookies
  - Safari
  - qualidade de dados
keywords:
  - GA4 view_cart maior que add_to_cart
  - funil GA4 inconsistente
  - GA4 novo usuário cookie Safari
  - funil aberto e fechado GA4
  - ITP Safari GA4
sobre:
  - Google Analytics 4
  - Web analytics
  - Otimização de conversão (CRO)
  - Privacidade em navegadores
imagem_og: ''
resposta_curta: "Nem sempre é bug. O GA4 pode mostrar mais \"ver carrinho\" do que \"adicionar ao carrinho\" porque conta eventos repetidos, porque o funil aberto aceita quem entra no meio, porque a adição aconteceu antes do período analisado ou porque o Safari apagou o cookie que identificava o cliente. A ordem barata é conferir o relatório e os cookies antes de mexer no código."
deck: "Um funil em que a etapa de depois é maior que a de antes parece erro de instalação, e às vezes é. Mas o GA4 tem pelo menos quatro motivos legítimos para mostrar esse número. Este estudo explica cada um, com base na documentação do Google e do WebKit, e mostra a ordem de investigação que a Ganica recomenda."
resumo:
  - "Um funil com mais \"ver carrinho\" do que \"adicionar ao carrinho\" é um padrão comum em diagnósticos, e **nem sempre indica erro** de instalação."
  - "O evento de ver o carrinho é enviado **a cada visualização**, enquanto a adição é enviada só quando um item entra no carrinho. Comparar contagem de eventos dos dois mede coisas diferentes."
  - "Na exploração de funil **aberto**, o GA4 aceita quem entra direto numa etapa do meio, como o cliente que volta com o carrinho já cheio."
  - "Segundo o Google, o navegador Safari limita a **7 dias** a vida dos cookies do GA4 de quem não volta ao site. Quem volta depois disso aparece como **usuário novo**, e, se o carrinho ficou salvo, já chega com ele montado."
  - "Por isso a ordem que a Ganica recomenda é: conferir o relatório, depois os cookies e o navegador, e só então o código."
faq:
  - pergunta: "O que é o evento view_cart no GA4?"
    resposta: "É o evento recomendado pelo Google para registrar que a pessoa abriu o carrinho, com os itens que estão nele. Ele não mede intenção de compra nova: mede a visita ao carrinho, que pode acontecer várias vezes com os mesmos produtos."
  - pergunta: "O Chrome também apaga o cookie do GA4?"
    resposta: "No computador e no Android, muito menos. Segundo a página de cookies do Google Analytics, o Chrome limita a vida dos cookies próprios a no máximo 400 dias, contra 7 dias no Safari para quem não volta ao site. No iPhone o cuidado é outro: segundo o WebKit, a prevenção de rastreamento vem ligada por padrão nos aplicativos que mostram páginas com o componente do motor do Safari (WKWebView), e navegadores do iPhone escolhidos como padrão também mostram páginas com esse componente. Por isso vale comparar iPhone com Android, e não só Safari com Chrome."
  - pergunta: "Usar o User-ID resolve o problema do usuário novo?"
    resposta: "Ajuda para quem faz login. Segundo a Central de Ajuda do Google Analytics, o User-ID liga o comportamento da mesma pessoa entre sessões e aparelhos, inclusive o que ela fez na mesma sessão antes de entrar na conta. Não resolve para quem navega e compra sem entrar na conta, e não refaz dados antigos."
  - pergunta: "Esse problema também afeta a taxa de conversão?"
    resposta: "Pode afetar a leitura dela. Se o mesmo cliente aparece como duas pessoas, o número de usuários sobe e a conversão por usuário cai, sem que nada tenha mudado na loja. Por isso a Ganica recomenda olhar a conversão também por navegador."
fontes: "Documentação oficial consultada em dezembro de 2026: Central de Ajuda do Google Analytics (Funnel exploration; Understand user metrics; Cookie usage on websites; User-ID; Segments in explorations; DebugView) e guia para desenvolvedores do Google Analytics (Measure ecommerce). WebKit (Tracking Prevention in WebKit, modificada em abril de 2023; Intelligent Tracking Prevention 2.1, fevereiro de 2019; App-Bound Domains, junho de 2020). Padrão de diagnóstico da Ganica sobre etapas posteriores maiores que as anteriores no GA4 (sem identificação de loja). A ordem de investigação é recomendação da Ganica."
fontes_urls:
  - "Funnel exploration, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/9327974"
  - "Understand user metrics, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/12253918?hl=en"
  - "Cookie usage on websites, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/11397207?hl=en"
  - "User-ID, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/9213390?hl=en"
  - "Segments in explorations, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/9304353?hl=en"
  - "Measure ecommerce, guia para desenvolvedores do Google Analytics | https://developers.google.com/analytics/devguides/collection/ga4/ecommerce"
  - "Tracking Prevention in WebKit (WebKit) | https://webkit.org/tracking-prevention/"
  - "App-Bound Domains (WebKit) | https://webkit.org/blog/10882/app-bound-domains/"
  - "Monitor events in DebugView, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/7201382?hl=en"
  - "Intelligent Tracking Prevention 2.1 (WebKit) | https://webkit.org/blog/8613/intelligent-tracking-prevention-2-1/"
cta_titulo: "O funil da sua loja conta a história certa?"
cta_texto: "Um diagnóstico de CRO começa conferindo se o funil do GA4 mede o que a equipe acha que mede, antes de decidir onde a loja perde venda."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics (GTM, GA4, PostHog, BigQuery, Looker Studio) e auditoria comportamental. Minha regra é simples: antes de analisar, garantir que o dado conta a verdade."
---

## Por que o GA4 mostra mais "ver carrinho" do que "adicionar ao carrinho"?

Quem monta o funil de compra (a sequência de passos até o pedido) no GA4 (Google Analytics 4, a ferramenta gratuita do Google que mede o que os visitantes fazem no site) espera que cada etapa seja menor que a anterior: menos gente adiciona ao carrinho do que vê o produto, menos gente vê o carrinho do que adiciona. Quando o funil do GA4 fica inconsistente e mostra mais "ver carrinho" (o evento `view_cart`) do que "adicionar ao carrinho" (`add_to_cart`), a primeira reação costuma ser chamar de bug e abrir um chamado para o time de tecnologia.

![GA4 com view_cart maior que add_to_cart: evento repetido, funil aberto, adição antes do período ou cookie apagado pelo Safari](/assets/img/estudos/ver-carrinho/ga4-view-cart-maior-que-add-to-cart.webp "Quatro explicações antes de mexer no código. Imagem: Ganica.")

Muitas vezes, porém, o GA4 está contando certo e o relatório está respondendo a outra pergunta. É um padrão que encontramos com frequência em diagnósticos: etapas posteriores maiores que as anteriores por causa de cookies e de funil aberto. Por isso a recomendação da Ganica é conferir o que o relatório conta antes de suspeitar da instalação.

Há pelo menos quatro explicações legítimas, e elas não se excluem: a forma de contar eventos, o funil aberto, o período do relatório e o cookie que o navegador apagou. As próximas seções tratam de cada uma, e a última mostra a ordem para investigar.

## O relatório está contando eventos ou pessoas?

A primeira coisa a conferir é se o relatório compara contagem de eventos (cada ação que o GA4 registra) ou número de usuários, porque os dois eventos se repetem de jeitos diferentes. Segundo o [guia de e-commerce para desenvolvedores do Google Analytics](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce), o `add_to_cart` é enviado quando a pessoa adiciona um item ao carrinho, e o `view_cart` quando ela abre o carrinho, com todos os itens que estão nele.

Isso quer dizer que um cliente que adiciona um produto e abre o carrinho três vezes, para conferir o frete, o total e o cupom, gera uma adição e três visualizações. Num relatório de eventos, o carrinho "vence" por três a um sem nenhum erro de instalação.

A [exploração de funil do GA4](https://support.google.com/analytics/answer/9327974) resolve parte disso, porque conta usuários, e não eventos. Segundo a Central de Ajuda, cada pessoa entra no funil uma vez e só a primeira sequência completa dela no período entra no relatório. Se o número estranho aparece num relatório de eventos e some na exploração de funil fechado, a explicação era a contagem.

## O que muda entre o funil aberto e o funil fechado no GA4?

No funil aberto, o GA4 aceita que a pessoa entre em qualquer etapa; no funil fechado, ela precisa começar pela primeira. Segundo a [Central de Ajuda do Google Analytics](https://support.google.com/analytics/answer/9327974), o exemplo de funil aberto da própria documentação mostra uma etapa posterior com mais usuários que a primeira, justamente porque há gente entrando no meio.

Num e-commerce, quem entra no meio do funil é um perfil conhecido: o cliente que montou o carrinho num dia e volta outro dia direto pelo ícone do carrinho, ou por um e-mail de lembrete. Ele abre o carrinho sem adicionar nada naquela visita. No funil aberto, ele aparece em "ver carrinho" sem ter passado por "adicionar ao carrinho".

A mesma lógica vale para o período do relatório. Se o cliente adicionou o produto no último dia do mês anterior e abriu o carrinho no primeiro dia do mês analisado, só a segunda ação cai dentro das datas.

A recomendação da Ganica é medir quantas pessoas entraram pelo meio. No funil fechado, o GA4 só aceita quem começa pela primeira etapa, então ali o carrinho nunca supera a adição. Por isso a pergunta útil é outra: quantas pessoas o funil aberto conta em "ver carrinho" a mais que o fechado? Para que essa diferença mostre só quem abriu o carrinho sem ter adicionado antes, monte os dois funis começando em `add_to_cart`. Se o funil começar em `view_item`, a diferença também inclui quem adicionou direto pela listagem e pulou a página de produto.

Com um [segmento de exploração](https://support.google.com/analytics/answer/9304353?hl=en) que inclui quem teve `view_cart` e exclui quem teve `add_to_cart` no período, dá para ver quem são essas pessoas: o navegador, se são novas ou recorrentes e por onde chegaram. Para a questão das datas, vale ampliar o período e ver se a inversão diminui.

## Como o Safari faz o mesmo cliente parecer um usuário novo?

O Safari faz o mesmo cliente parecer novo porque apaga, depois de alguns dias sem visita, o cookie que o GA4 usa para reconhecer o aparelho (cookie é um pequeno arquivo que o navegador guarda entre uma visita e outra). Segundo a [página de cookies do Google Analytics](https://support.google.com/analytics/answer/11397207?hl=en), o cookie `_ga` serve para distinguir usuários e dura dois anos por padrão, mas os navegadores limitam essa duração quando a pessoa não volta: no máximo 400 dias no Chrome e 7 dias no Safari.

A explicação está no mecanismo de privacidade do Safari, chamado de prevenção inteligente de rastreamento (ITP, sigla em inglês de Intelligent Tracking Prevention). A [documentação do WebKit](https://webkit.org/tracking-prevention/), o motor do Safari, diz que o navegador apaga os cookies criados por código JavaScript, junto com outros dados guardados pelo site, depois de sete dias sem interação da pessoa com o site. O [anúncio do ITP 2.1](https://webkit.org/blog/8613/intelligent-tracking-prevention-2-1/), de 2019, já limitava a sete dias a validade desses cookies. Na instalação comum, a que roda só no navegador, as tags do GA4 gravam o `_ga` por JavaScript. A mesma página do WebKit descreve um prazo ainda mais curto: quando a pessoa chega por um link com identificadores de clique nos parâmetros, os cookies criados por JavaScript na página de chegada valem só 24 horas.

O carrinho da loja, por outro lado, pode durar mais quando fica guardado no servidor da loja, por exemplo na conta do cliente. Se o carrinho fica só no armazenamento do navegador, o Safari pode apagá-lo junto com o cookie, e então esse efeito não aparece. Por isso o cliente que volta pelo Safari depois de uma semana aparece no GA4 como alguém que nunca esteve no site. Segundo a [página de métricas de usuário do Google Analytics](https://support.google.com/analytics/answer/12253918?hl=en), usuário novo é quem registra o evento de primeira visita (`first_visit`). Sem o cookie, o GA4 não reconhece o aparelho e registra uma nova primeira visita para esse cliente. Ele já chega com o carrinho cheio, abre o carrinho e entra no funil pelo meio. Por isso ampliar o período não resolve esse caso: a adição antiga ficou presa a outro identificador, e só o funil aberto mostra essa pessoa. O estudo sobre [conversão de novos e recorrentes](/conversao-por-canal-novo-vs-recorrente.html) mostra o mesmo efeito na leitura por canal.

| Explicação | Como confirmar no GA4 |
|---|---|
| Contagem de eventos | Comparar com a exploração de funil, que conta usuários |
| Funil aberto | Comparar "ver carrinho" no funil aberto e no fechado: a diferença é quem entrou pelo meio |
| Período do relatório | Ampliar as datas e ver se a inversão diminui |
| Cookie apagado pelo Safari | Abrir o funil por navegador e por sistema: comparar Safari e iPhone com Chrome no computador e no Android |
| Erro de instalação | Fazer a jornada no modo de depuração e contar os disparos |

*Tabela: leitura da Ganica, com base na documentação do Google Analytics e do WebKit citada no texto.*

## Quando a inversão é mesmo erro de instalação?

A inversão é erro de instalação quando ela continua depois que o relatório, o funil e o navegador foram descartados. Os dois erros possíveis são opostos: o `view_cart` disparando quando a pessoa não abriu o carrinho, por exemplo em toda página que mostra um resumo do carrinho, ou o `add_to_cart` deixando de disparar em algum caminho de compra. Um terceiro erro, o `view_cart` disparando duas vezes na mesma abertura, infla os relatórios de eventos, mas não a exploração de funil, que conta cada pessoa uma vez.

Essa duplicidade costuma nascer de tags sobrepostas no gerenciador de tags, um caso descrito no guia de [auditoria de rastreamento no GA4](/auditoria-rastreamento-ga4-gtm-ecommerce.html). O `add_to_cart` que deixa de disparar aparece quando a loja tem mais de um jeito de colocar o produto no carrinho, como o botão de compra direto na listagem, a compra de um produto sugerido no próprio carrinho ou o botão "comprar de novo", e só um deles foi instalado. O estudo sobre o [botão de comprar na listagem](/botao-comprar-listagem-produtos-heatmap.html) mostra como esses atalhos mudam a jornada.

## Qual é a ordem barata para investigar o funil?

A ordem barata é ir da configuração para o código: primeiro o que se resolve com cliques no relatório, por último o que exige desenvolvedor. A sequência que a Ganica recomenda é esta:

1. **Confira as datas do relatório.** Antes de comparar qualquer número, confirme se o filtro de data é mesmo o período que você quer analisar.
2. **Troque eventos por usuários.** Monte a exploração de funil, que conta pessoas, em vez de comparar a contagem dos dois eventos.
3. **Compare o funil aberto com o fechado, os dois começando em `add_to_cart`.** A diferença em "ver carrinho" mostra quantas pessoas entraram pelo meio. Num segmento com quem viu o carrinho e não adicionou nada no período, veja quem são essas pessoas.
4. **Amplie o período.** Se a inversão diminui, parte dela vinha de adições feitas antes das datas analisadas.
5. **Abra o funil por navegador.** Se a inversão se concentra no Safari, o cookie apagado é a explicação mais provável. Compare também iPhone com Android: segundo o [WebKit](https://webkit.org/blog/10882/app-bound-domains/), a mesma prevenção de rastreamento vem ligada por padrão nos aplicativos do iPhone que usam o motor do Safari, e o corte só por navegador pode esconder parte do efeito.
6. **Liste todos os caminhos de adição ao carrinho** e faça cada um no modo de depuração do GA4 (o [DebugView](https://support.google.com/analytics/answer/7201382?hl=en), que mostra em tempo real os eventos do aparelho em que o modo de depuração foi ligado, por exemplo pelo Tag Assistant ou pelo modo de visualização do Tag Manager), conferindo se o `add_to_cart` dispara uma vez em todos.
7. **Conte os disparos do `view_cart`** numa única abertura do carrinho. Mais de um disparo é sinal de tag repetida. Confira também se ele dispara em páginas onde o carrinho não foi aberto.
8. **Registre o que encontrou e a data da correção**, para que ninguém compare depois um período medido errado com outro medido certo.

Essa ordem também ensina uma lição de método: a primeira leitura de um número estranho costuma ser "bug", e ela pode estar errada. Corrigir a leitura antes de corrigir o código pode poupar horas de tecnologia, e a mesma conferência é o ponto de partida de um [diagnóstico de CRO](/#diagnostico). O estudo sobre [conversão do checkout por dispositivo](/conversao-checkout-mobile-funil-por-dispositivo.html) mostra o passo seguinte, quando o funil já é confiável. Com o funil conferido, uma [consultoria de CRO para e-commerce](/consultoria-de-ecommerce/) parte dele para decidir o que corrigir.

## O que ainda não sabemos

A documentação consultada não diz quanto do tráfego de uma loja brasileira chega pelo Safari, e essa parcela muda o tamanho do efeito do cookie apagado. Cada loja precisa olhar o próprio relatório por navegador para saber se o problema é grande ou pequeno.

Também não há, nas fontes oficiais, uma medida de quantos clientes voltam ao carrinho depois de mais de uma semana. Por isso este estudo trata o cookie apagado como uma explicação a confirmar, e não como a causa provável de toda inversão. A documentação do Google e do WebKit foi consultada em dezembro de 2026.
