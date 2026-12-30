---
title: "Carrinho abandonado: como descobrir em que etapa a sua loja perde a venda"
seo_title: "Carrinho abandonado: como achar a etapa que perde a venda"
og_title: "Carrinho abandonado: em que etapa a sua loja perde a venda?"
description: "Carrinho abandonado: como medir no GA4 em que etapa, do carrinho ao pedido, a venda se perde, o que cada queda sugere e o que conferir antes de recuperar."
twitter_description: "Antes de mandar mensagem de carrinho abandonado, descubra onde a venda se perde. O passo a passo no GA4, da adição ao carrinho ao pedido, etapa por etapa."
slug: carrinho-abandonado-diagnostico-ga4
date: '2026-12-29'
hora: "06:59"
updated: '2026-12-29'
rascunho: false
breadcrumb: Carrinho abandonado
secao: E-commerce
card_kicker: "Técnico · Carrinho abandonado"
tema: mensuracao
card_destaque: "Primeiro a etapa, depois a mensagem"
card_titulo: "Carrinho abandonado: como descobrir em que etapa a sua loja perde a venda."
card_resumo: "Como separar abandono de carrinho e de checkout, medir a perda de cada etapa no GA4, ler o que cada queda sugere e conferir o rastreamento antes de investir em recuperação."
tags_artigo:
  - carrinho abandonado
  - checkout
  - GA4
  - funil de conversão
  - LGPD
keywords:
  - carrinho abandonado
  - abandono de carrinho como analisar
  - taxa de abandono de carrinho GA4
  - abandono de checkout
  - funil de compra GA4
sobre:
  - Abandono de carrinho
  - Google Analytics 4
  - Funil de conversão
  - Otimização de conversão (CRO)
imagem_og: ''
resposta_curta: "Para entender o carrinho abandonado, meça em que etapa a venda se perde antes de pensar em recuperação. No GA4, o funil que vai de adicionar ao carrinho até a compra, passando por iniciar o checkout, informar a entrega e informar o pagamento, mostra a perda de cada passagem. A etapa com a maior queda indica o que investigar primeiro, depois de conferir o rastreamento."
deck: "Carrinho abandonado não é um problema só, é uma soma de quedas em etapas diferentes. Este guia mostra como achar cada queda no GA4, o que ela sugere e o que conferir antes de gastar com mensagem de recuperação."
resumo:
  - "A taxa média de abandono de carrinho reunida pelo **Baymard Institute** é de **70,22%**, média de 50 estudos publicados entre 2006 e 2025. Parte desse abandono é de quem só estava olhando."
  - "**Abandono de carrinho** e **abandono de checkout** são perdas diferentes: a primeira acontece antes de começar a pagar; a segunda, no meio do pagamento."
  - "O GA4 já tem dois relatórios prontos, **Jornada de compra** e **Jornada de finalização de compra**, que mostram a taxa de abandono de cada passagem, com o aparelho como detalhamento padrão."
  - "Uma exploração de funil do `add_to_cart` ao `purchase` permite ver também o **tempo entre etapas**, a **próxima ação** e a **evolução no período**."
  - "Antes de concluir, confira o rastreamento. Depois, recuperação por mensagem só com base legal na LGPD."
faq:
  - pergunta: "Qual é uma taxa de abandono de carrinho normal?"
    resposta: "Não existe um número certo para toda loja. A média reunida pelo Baymard é de 70,22%, mas os estudos que entram nela vão de 55% a 84%, e o próprio instituto diz que a taxa depende do setor, do aparelho e de como a medição define o carrinho. Mais útil que comparar com a média é comparar a loja com ela mesma, etapa por etapa, ao longo do tempo."
  - pergunta: "Como calcular a taxa de abandono de carrinho?"
    resposta: "Divida as compras pelos carrinhos criados no mesmo período, subtraia o resultado de 1 e multiplique por 100. É a fórmula que o Baymard usa. No GA4, a conta mais limpa é por usuários, num funil fechado: 1 menos (quem comprou ÷ quem adicionou ao carrinho), vezes 100."
  - pergunta: "Mandar e-mail de carrinho abandonado resolve o problema?"
    resposta: "Pode recuperar parte das vendas, mas não corrige a causa. Se a queda está no frete ou num erro de pagamento, a mensagem traz o cliente de volta para o mesmo obstáculo. Por isso a recomendação da Ganica é medir a etapa antes de investir em recuperação."
  - pergunta: "Preciso de alguma ferramenta além do GA4?"
    resposta: "Para achar a etapa, o GA4 com os eventos de e-commerce basta. Para entender por que a pessoa desistiu naquela etapa, ajudam a gravação de sessão, o teste de compra feito pela própria equipe e a conversa com o atendimento."
fontes: "Baymard Institute, Cart Abandonment Rate Statistics: média de 50 estudos publicados entre 2006 e 2025 e motivos de abandono da pesquisa mais recente do instituto com compradores online dos Estados Unidos, página consultada em dezembro de 2026. Central de Ajuda do Google Analytics (Purchase journey report; Checkout journey report; Funnel exploration; Ecommerce exploration solutions) e referência de eventos do GA4 para desenvolvedores, consultadas em dezembro de 2026. Lei 13.709/2018 (LGPD), Planalto. Caso técnico da Ganica sem identificação de loja. O funil com 1.000 pessoas é um exemplo hipotético."
fontes_urls:
  - "Cart Abandonment Rate Statistics (Baymard Institute) | https://baymard.com/lists/cart-abandonment-rate"
  - "Purchase journey report (Central de Ajuda do Google Analytics) | https://support.google.com/analytics/answer/13128171"
  - "Checkout journey report (Central de Ajuda do Google Analytics) | https://support.google.com/analytics/answer/14000977"
  - "Funnel exploration (Central de Ajuda do Google Analytics) | https://support.google.com/analytics/answer/9327974"
  - "Ecommerce exploration solutions (Central de Ajuda do Google Analytics) | https://support.google.com/analytics/answer/12216232"
  - "Recommended events reference (Google for Developers) | https://developers.google.com/analytics/devguides/collection/ga4/reference/events"
  - "Lei Geral de Proteção de Dados, Lei 13.709/2018 (Planalto) | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm"
cta_titulo: "Em que etapa a sua loja perde a venda?"
cta_texto: "Um diagnóstico de CRO confere o rastreamento, mede a queda de cada etapa do carrinho ao pedido e mostra o que corrigir primeiro."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics (GTM, GA4, PostHog, BigQuery, Looker Studio) e auditoria comportamental. Minha regra é simples: antes de analisar, garantir que o dado conta a verdade."
---

## Por que o carrinho abandonado pede diagnóstico antes da recuperação?

Carrinho abandonado é quando a pessoa coloca produtos no carrinho da loja virtual e vai embora sem comprar. A reação mais comum é configurar uma mensagem de recuperação por e-mail ou WhatsApp. Só que a mensagem traz o cliente de volta ao mesmo caminho, e, se o obstáculo continua lá, ele tende a desistir de novo.

Segundo o [Baymard Institute](https://baymard.com/lists/cart-abandonment-rate), que reúne 50 estudos publicados entre 2006 e 2025, a taxa média de abandono de carrinho é de 70,22%, com estudos que vão de 55% a 84%. Parte disso não tem conserto: na pesquisa mais recente do instituto, com compradores online dos Estados Unidos, 42% disseram ter abandonado um carrinho porque só estavam olhando ou ainda não estavam prontos para comprar.

Os outros motivos, em boa parte, dependem da loja e aparecem em etapas diferentes. Por isso o primeiro passo é saber em que etapa a venda se perde. Este guia mostra como fazer isso com o GA4 (Google Analytics 4, a ferramenta gratuita do Google que mede o que os visitantes fazem no site).

## Abandono de carrinho e abandono de checkout são a mesma coisa?

Não. Abandono de carrinho é a pessoa que adicionou produtos e não começou a finalizar a compra. Abandono de checkout é a pessoa que começou a finalizar, preencheu parte dos dados de entrega ou de pagamento e parou no meio.

Quem para no carrinho muitas vezes ainda está decidindo: compara preço, calcula o frete, espera uma data melhor. Quem para no checkout costuma estar mais perto de comprar e esbarrar num obstáculo, como um cadastro obrigatório, um frete que só apareceu ali ou um pagamento recusado. Por isso, a perda no checkout tende a ter causas mais concretas para procurar.

As fontes nem sempre separam as duas, e o próprio Baymard lembra que a taxa depende de como a medição define o carrinho. Por isso, compare a loja com ela mesma, na mesma definição.

## Quais eventos do GA4 marcam cada etapa da compra?

Cada etapa da compra corresponde a um evento de e-commerce, o registro que a loja envia ao GA4 quando o visitante faz aquela ação. A [referência de eventos do Google](https://developers.google.com/analytics/devguides/collection/ga4/reference/events) define os nomes que os relatórios usam:

| Etapa da compra | Evento do GA4 |
|---|---|
| Adicionou um produto ao carrinho | `add_to_cart` |
| Começou a finalizar a compra | `begin_checkout` |
| Enviou os dados de entrega | `add_shipping_info` |
| Enviou os dados de pagamento | `add_payment_info` |
| Concluiu a compra | `purchase` |

*Tabela: nomes dos eventos conforme a documentação do Google Analytics.*

Dois parâmetros opcionais ajudam no diagnóstico. O `shipping_tier`, no envio da entrega, registra a modalidade de frete escolhida. O `payment_type`, no envio do pagamento, registra o meio de pagamento. Com eles, a loja vê se a perda se concentra numa modalidade de frete ou num meio de pagamento. Se não aparecerem como dimensão nos relatórios, registre-os no Administrador como dimensão personalizada (um campo que você cria para o GA4 mostrar esse parâmetro nos relatórios).

## Onde o GA4 já mostra a taxa de abandono pronta?

O GA4 tem dois relatórios prontos para isso, na área de Monetização. O [relatório Jornada de compra](https://support.google.com/analytics/answer/13128171) acompanha o início da sessão, a visualização do produto, a adição ao carrinho, o início do checkout e a compra. O [relatório Jornada de finalização de compra](https://support.google.com/analytics/answer/14000977) abre o checkout em quatro passos: início, entrega, pagamento e compra.

Os dois mostram, abaixo de cada barra, a taxa de abandono, que a documentação da Jornada de finalização de compra define como a porcentagem de usuários perdidos entre uma etapa e a seguinte. Os dois usam, por padrão, funil fechado (só conta quem entrou pela primeira etapa) e trazem a categoria do dispositivo como detalhamento padrão.

Se os relatórios não aparecem no menu, um administrador ou editor da propriedade pode incluí-los pela Biblioteca. Eles também dependem dos eventos da tabela: no Shopify, segundo a documentação, o `add_shipping_info` precisa ser configurado à parte.

## Como montar o funil do carrinho ao pedido numa exploração?

Os relatórios prontos não podem ser personalizados, mas a documentação permite abri-los como exploração. A [exploração de funil](https://support.google.com/analytics/answer/9327974) é a ferramenta do GA4 que mostra quantos usuários avançam por etapas que você define e traz recursos que os relatórios não têm:

1. **Crie a exploração.** Em Explorar, escolha o modelo de funil e um período sem campanha fora do comum.
2. **Defina as etapas.** Use os cinco eventos da tabela, do `add_to_cart` ao `purchase`.
3. **Comece pelo funil fechado.** No fechado, o usuário precisa entrar pela primeira etapa; no aberto, pode entrar em qualquer uma. O fechado responde à pergunta "de quem adicionou ao carrinho, quantos compraram".
4. **Detalhe por aparelho.** Coloque a Categoria do dispositivo como detalhamento. A documentação avisa que cada usuário é contado só no primeiro valor que se aplica a ele.
5. **Ligue o tempo entre etapas.** A opção de mostrar o tempo decorrido calcula o tempo médio entre uma etapa e a seguinte. Uma etapa muito mais lenta que as outras merece investigação.
6. **Veja a próxima ação.** Escolha uma dimensão, como o título da página, para ver as ações mais comuns logo depois de cada etapa.
7. **Olhe a evolução no tempo.** O funil com tendências mostra cada etapa num gráfico de linha ao longo do período. Uma queda que começa numa data específica costuma apontar para uma mudança no site ou na medição naquele dia.

O funil conta usuários, não eventos, e cada pessoa entra uma vez no período. Para comparar grupos, como clientes novos e recorrentes, dá para aplicar até quatro segmentos. Se a perda está no celular, veja [o funil de conversão por dispositivo](/conversao-checkout-mobile-funil-por-dispositivo.html).

## Como ler as quedas de cada etapa?

A leitura começa pela maior queda, mas sem tratar o número como causa. Num exemplo hipotético, de 1.000 pessoas que adicionaram ao carrinho, 450 iniciaram o checkout, 380 enviaram a entrega, 300 enviaram o pagamento e 210 compraram. O abandono total foi de 79%, mas ele se divide assim: 55% entre o carrinho e o checkout, 16% entre o início do checkout e a entrega, 21% entre a entrega e o pagamento e 30% entre o pagamento e a compra.

| Onde está a maior queda | O que investigar primeiro |
|---|---|
| Do carrinho ao início do checkout | Frete e prazo calculados no carrinho e considerados altos, preço total, quem só estava comparando |
| Do início do checkout à entrega | Cadastro obrigatório, formulário longo, erro no CEP |
| Da entrega ao pagamento | Valor do frete ou prazo que só aparece nessa etapa |
| Do pagamento à compra | Pagamento recusado, troca de aplicativo no Pix, compra que não foi registrada |

*Tabela: leitura da Ganica com exemplo hipotético. São hipóteses para investigar, não causas comprovadas.*

A pesquisa do Baymard ajuda a priorizar as hipóteses. Deixando de lado quem só estava olhando, os motivos mais citados foram custos extras altos, como frete e taxas (40%), entrega lenta (20%), falta de confiança para informar o cartão (19%), a exigência de criar conta (18%), um checkout longo ou complicado (17%) e erros no site (17%). Entre os demais estão não conseguir ver o custo total antes (12%) e cartão recusado (10%).

No exemplo, a maior queda (55%) está antes do checkout. Parte dela é de quem só estava olhando; na parte que depende da loja, a primeira hipótese é o custo do frete calculado no carrinho. Quando o anúncio prometeu um frete ou um preço que o carrinho não confirma, o estudo sobre [a promessa do anúncio no checkout](/integridade-marca-promessa-anuncio-checkout.html) mostra como conferir cada tela. Se a resposta for frete grátis, o estudo sobre [frete grátis e valor mínimo](/frete-gratis-valor-minimo-ecommerce.html) mostra como definir a régua sem perder margem. Já a queda de 30% no fim pede, antes, a conferência do rastreamento.

## O que conferir no rastreamento antes de concluir?

Antes de mexer no checkout, confirme que o funil está medindo certo. Um evento que deixa de disparar cria uma queda falsa. Já o evento em dobro não altera o funil, que conta pessoas, mas infla as contagens por evento, como adições ao carrinho e inícios de checkout. A documentação do Google lembra, nas [soluções de exploração de e-commerce](https://support.google.com/analytics/answer/12216232), que um abandono alto em qualquer ponto também pode sinalizar um problema técnico.

Num projeto de e-commerce em que atuamos, um evento era contado em dobro por estruturas de tags sobrepostas no Google Tag Manager (a ferramenta que instala os códigos de medição). O problema foi confirmado no DebugView, a tela de depuração do GA4, e resolvido com a consolidação das tags. Erros assim não aparecem no funil, mas distorcem as contagens e a leitura de qualquer relatório por evento.

Faça três conferências:

1. **Compra registrada.** O evento `purchase` exige o `transaction_id`, o código único do pedido, que segundo a referência do Google ajuda a evitar compras duplicadas. Compare os pedidos do GA4 com os pedidos pagos da loja.
2. **Etapa pulada.** Se algum meio de pagamento não dispara o `add_payment_info`, quem paga por ele cai do funil fechado e cria uma queda falsa.
3. **Ordem dos eventos.** Faça uma compra de teste e veja no DebugView se a entrega vem antes do pagamento, como no funil. Se o seu checkout inverte a ordem, inverta as etapas na exploração. E quando, no relatório de eventos, o evento de uma etapa aparece mais que o da anterior, o estudo sobre [ver carrinho maior que adicionar ao carrinho](/ga4-ver-carrinho-maior-que-adicionar-ao-carrinho.html) explica as causas comuns.

O guia de [auditoria de rastreamento no GA4](/auditoria-rastreamento-ga4-gtm-ecommerce.html) traz a lista completa.

## Quando vale investir em recuperação de carrinho?

A recomendação da Ganica é investir em recuperação depois de corrigir o obstáculo da etapa com maior queda, e só para quem pode receber a mensagem. A [Lei Geral de Proteção de Dados (LGPD)](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) exige uma base legal, ou seja, um motivo previsto na lei, para usar o e-mail ou o telefone do cliente.

Duas bases se aplicam. O consentimento, que a lei permite revogar a qualquer momento. E o legítimo interesse, que exige usar só os dados estritamente necessários e ser transparente com o titular, e não vale quando os direitos dele prevalecem. A recomendação da Ganica é seguir o caminho mais seguro: pedir a permissão de contato de forma clara, separada da compra, com saída fácil em toda mensagem, e confirmar a base escolhida com o jurídico da loja.

A mensagem também tende a ser mais útil quando nasce do diagnóstico. Se a maior queda era o frete, a mensagem pode trazer o prazo e o custo de entrega. Se era o pagamento, pode oferecer outro meio. Para saber se funcionou, acompanhe se a queda daquela etapa diminui no funil, e não só quantas mensagens geraram venda.

## O que ainda não sabemos

A média de 70,22% do Baymard junta 50 estudos publicados entre 2006 e 2025, e os motivos de abandono vêm de compradores dos Estados Unidos, numa pesquisa cuja amostra e ano a página não informa. Não encontramos levantamento público, com método aberto, que meça o abandono por etapa em lojas brasileiras.

O GA4 também tem limites. Ele só registra os eventos que chegam, e a recusa de consentimento ou um bloqueador podem deixar parte das visitas de fora. Por isso as taxas servem para comparar etapas e períodos da mesma loja, e não como valor exato.

A queda mostra onde olhar; a gravação de sessão e a compra de teste mostram o porquê. Achar a etapa, conferir a medição e estimar quanto a correção vale em receita é o começo de um [diagnóstico de CRO da Ganica](/#diagnostico), o trabalho de aumentar a parte das visitas que vira venda. Quando a correção envolve checkout, frete e medição ao mesmo tempo, vale tratar essas frentes juntas numa [consultoria de e-commerce](/consultoria-de-ecommerce/). O guia sobre [como aumentar as vendas online](/como-aumentar-vendas-online.html) mostra onde o carrinho entra entre as alavancas de venda.
