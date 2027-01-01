---
title: "Venda sem origem no GA4: por que a compra aparece como Direto ou (not set)"
seo_title: "Venda sem origem no GA4: Direto, (not set) e Não atribuído"
og_title: "A venda veio de onde? Por que o GA4 joga compras em Direto e (not set)"
description: "Venda sem origem no GA4 tem causa: gateway de pagamento, link sem UTM, tag fora de ordem ou compra enviada pelo servidor. Veja como achar e corrigir cada uma."
twitter_description: "Quando o GA4 joga as vendas em Direto, Não atribuído ou (not set), o investimento em mídia é julgado com o dado errado. As causas e a ordem para corrigir."
slug: venda-sem-origem-ga4-direto-not-set
date: '2026-12-22'
hora: "06:55"
updated: '2026-12-22'
rascunho: false
breadcrumb: Venda sem origem no GA4
secao: E-commerce
card_kicker: "Técnico · Rastreamento"
tema: mensuracao
card_destaque: "Origem antes de verba"
card_titulo: "Venda sem origem no GA4: por que a compra aparece como Direto ou (not set)."
card_resumo: "O que significam Direto, Não atribuído e (not set), como o gateway de pagamento, o link sem UTM e a tag fora de ordem tiram a origem da venda, e a ordem para corrigir, com cada ponto conferido na documentação do Google."
tags_artigo:
  - GA4
  - atribuição
  - UTM
  - gateway de pagamento
  - qualidade de dados
keywords:
  - venda sem origem no GA4
  - tráfego direto GA4
  - (not set) GA4
  - não atribuído GA4
  - referência indesejada GA4 gateway de pagamento
sobre:
  - Google Analytics 4
  - Atribuição de marketing
  - Web analytics
  - Otimização de conversão (CRO)
imagem_og: ''
resposta_curta: "Uma venda sem origem no GA4 costuma ter uma causa que dá para achar: o retorno do gateway de pagamento sem estar na lista de referências indesejadas, links de e-mail ou WhatsApp sem UTM, a tag do Google carregando depois dos eventos ou a compra enviada pelo servidor sem o identificador da sessão. Cada causa deixa um sinal diferente no relatório."
deck: "Quando boa parte das vendas cai em Direto, Não atribuído ou (not set), a loja perde a capacidade de dizer qual canal vende. Este estudo explica o que cada rótulo significa, de onde vem cada um e a ordem para corrigir, com base na documentação oficial do Google Analytics."
resumo:
  - "**Direto** é quem chega por link salvo ou digitando o endereço; **Não atribuído** é o tráfego que não se encaixa em nenhuma regra de canal; **(not set)** indica que faltou um dado, como a informação da sessão ou um parâmetro do link."
  - "Segundo o Google, o pagamento num site de terceiro é um dos usos comuns da lista de **referências indesejadas**: sem configurar, o domínio do intermediador pode aparecer como origem da venda."
  - "Parâmetro de UTM que falta (`utm_source`, `utm_medium` ou `utm_campaign`) aparece como (not set), e um meio que não bate com as regras de canal cai em **Não atribuído**."
  - "Tag do Google carregando tarde e compra enviada pelo servidor sem o identificador da sessão criam vendas sem origem que nenhum ajuste de relatório recupera."
  - "A ordem que a Ganica recomenda vai do mais barato ao mais caro: medir o tamanho do problema, lista de referências, domínio do checkout, padrão de UTM, ordem das tags e, por último, o envio pelo servidor."
faq:
  - pergunta: "Venda em Direto quer dizer que o cliente digitou o endereço da loja?"
    resposta: "Às vezes. Pela definição do Google, Direto é quem chega por um link salvo ou digitando o endereço. Só que o GA4 só deixa a visita em Direto quando não acha nenhuma origem anterior daquele navegador na janela de atribuição, e por isso parte do Direto pode ser origem perdida no caminho, e não cliente fiel."
  - pergunta: "Corrigir a lista de referências indesejadas arruma os meses anteriores?"
    resposta: "A Central de Ajuda não diz que a lista vale para dados já coletados, então a recomendação da Ganica é tratá-la como correção daqui para a frente e anotar a data da mudança. O que o Google diz que vale para o passado é o grupo de canais personalizado, que reorganiza os dados já registrados."
  - pergunta: "Posso criar um canal só para o WhatsApp?"
    resposta: "Pode, com um grupo de canais personalizado. Segundo a Central de Ajuda, uma propriedade comum do GA4 (não 360) aceita dois grupos personalizados, além do grupo padrão, com até 50 canais cada, e eles podem ser aplicados aos relatórios de forma retroativa. Para isso funcionar, os links do WhatsApp precisam de UTM com valores fixos."
  - pergunta: "O GA4 dá crédito de venda para o canal Direto?"
    resposta: "Só em último caso. Segundo a Central de Ajuda, os modelos de atribuição do GA4 tiram o crédito das visitas diretas, a não ser que o caminho até a compra tenha sido só de visitas diretas. Por isso uma venda em Direto no relatório de atribuição indica que o GA4 não viu nenhuma outra origem no período considerado."
fontes: "Documentação oficial consultada em dezembro de 2026: Central de Ajuda do Google Analytics (Traffic-source dimensions e grupo de canais padrão; Tagging best practices to avoid unassigned, (not set), and direct traffic issues; What the value (not set) means in your reports; Identify unwanted referrals; Set up cross-domain measurement; URL builders; Attribution; Custom channel groups; Session; User acquisition report vs. Traffic acquisition report) e guia para desenvolvedores do Measurement Protocol (Sending events). Padrão de diagnóstico da Ganica sobre auditar a medição antes de concluir (sem identificação de loja). A ordem de investigação é recomendação da Ganica."
fontes_urls:
  - "Traffic-source dimensions e grupo de canais padrão, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/9756891?hl=en"
  - "Tagging best practices to avoid unassigned, (not set), and direct traffic issues, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/14847402?hl=en"
  - "What the value (not set) means in your reports, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/13504892"
  - "Identify unwanted referrals, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/10327750?hl=en"
  - "Set up cross-domain measurement, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/10071811?hl=en"
  - "URL builders: Collect campaign data with custom URLs, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/10917952"
  - "Attribution, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/10596866?hl=en"
  - "Custom channel groups, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/13051316"
  - "Session, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/12798876?hl=en"
  - "User acquisition report vs. Traffic acquisition report, Central de Ajuda do Google Analytics | https://support.google.com/analytics/answer/14731736?hl=en"
  - "Send Measurement Protocol events, guia para desenvolvedores do Google Analytics | https://developers.google.com/analytics/devguides/collection/protocol/ga4/sending-events?hl=en"
cta_titulo: "A sua loja sabe qual canal vende?"
cta_texto: "Um diagnóstico de CRO começa conferindo se cada venda chega ao GA4 com a origem certa, antes de decidir onde investir a próxima verba."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics (GTM, GA4, PostHog, BigQuery, Looker Studio) e auditoria comportamental. Minha regra é simples: antes de analisar, garantir que o dado conta a verdade."
---

## Por que o GA4 mostra vendas como Direto, Não atribuído ou (not set)?

Quem abre o relatório de aquisição do GA4 (Google Analytics 4, a ferramenta gratuita do Google que mede o que os visitantes fazem no site) espera ver cada venda ligada ao canal que trouxe o cliente. Quando uma fatia grande aparece como "Direto", "Não atribuído" ou "(not set)", a venda sem origem no GA4 vira um problema de dinheiro, porque a sua loja passa a julgar a mídia com uma parte das compras faltando.

Os três rótulos parecem iguais, mas dizem coisas diferentes. Segundo a [página de dimensões de origem de tráfego do Google Analytics](https://support.google.com/analytics/answer/9756891?hl=en), Direto é o canal de quem chega por um link salvo ou digitando o endereço, e o GA4 o reconhece pela origem "(direct)" com meio "(none)" ou "(not set)". Não atribuído (Unassigned, em inglês) é o canal que sobra quando nenhuma regra de canal se encaixa. Já o (not set) marca um dado que faltou: segundo a [Central de Ajuda sobre boas práticas de marcação](https://support.google.com/analytics/answer/14847402?hl=en), ele aparece, por exemplo, quando falta informação de sessão (o conjunto de ações de uma visita) ou de usuário.

Cada rótulo aponta para um tipo de falha. Por isso, antes de concluir que o cliente "veio direto", a recomendação da Ganica é auditar a medição. É um padrão que encontramos com frequência em diagnósticos: o dado costuma errar antes do cliente.

## A origem da compra é a mesma da sessão?

Nem sempre: o GA4 pode mostrar a mesma compra com origens diferentes, conforme a versão do relatório, e por isso a primeira conferência é no próprio relatório. A mesma página do Google explica que o GA4 tem três versões do grupo de canais: a da sessão, que mostra a origem de cada visita; a do primeiro usuário, que guarda o canal da primeira visita; e a do evento, que usa o modelo de atribuição da propriedade, que por padrão é o baseado em dados.

Nas versões de sessão e de evento, o Direto só leva crédito em último caso. Segundo a [Central de Ajuda sobre os relatórios de aquisição](https://support.google.com/analytics/answer/14731736?hl=en), a sessão segue o último clique não direto, dentro de uma janela que por padrão é de 90 dias: no exemplo do Google, quem chega pela busca e volta digitando o endereço dentro da janela tem as visitas seguintes creditadas à busca; fora dela, elas ficam em Direto. E, segundo a [Central de Ajuda sobre atribuição](https://support.google.com/analytics/answer/10596866?hl=en), os modelos do GA4 só dão crédito ao Direto quando o caminho até a compra teve apenas visitas diretas.

Por isso uma venda em Direto quer dizer que o GA4 não achou nenhuma origem anterior daquele navegador dentro da janela. Pode ser cliente antigo, mas também pode ser origem perdida no caminho, e o primeiro suspeito está no próprio checkout.

## Como o gateway de pagamento tira a venda do canal certo?

O gateway de pagamento tira a venda do canal certo quando o cliente sai da loja para pagar numa página do intermediador (a empresa que processa o pagamento) e volta para a página de confirmação. A [Central de Ajuda sobre referências indesejadas](https://support.google.com/analytics/answer/10327750?hl=en) usa justamente esse caso como exemplo: o comprador paga no domínio de um processador de pagamento e retorna ao site. Sem configuração, o GA4 pode registrar o domínio do intermediador como a origem da visita que terminou em compra, e a venda deixa de aparecer no anúncio ou no e-mail que trouxe o cliente.

A correção está no próprio GA4. Ao incluir o domínio na lista de referências indesejadas, o Google acrescenta o parâmetro `ignore_referrer=true` aos eventos dessa visita, e o domínio deixa de contar como origem. O caminho é Administrador, Coleta e modificação de dados, Fluxos de dados, o fluxo da web, Definir as configurações da tag, Mostrar tudo e Listar indicações indesejadas. A lista aceita até 50 regras por fluxo e exige acesso de editor. A mesma página faz um alerta: colocar o parâmetro à mão em todas as páginas pode apagar a origem de visitas legítimas.

Quando o checkout fica em outro domínio da própria loja, a solução é outra. Segundo a [Central de Ajuda sobre medição entre domínios](https://support.google.com/analytics/answer/10071811?hl=en), sem essa configuração cada domínio cria seus próprios identificadores, e a mesma pessoa conta como duas. Com ela, o GA4 leva o identificador de um domínio para o outro por um parâmetro na URL, o `_gl`, desde que todas as páginas usem o mesmo ID de tag (o código G-). A própria página avisa que redirecionamentos podem apagar esse parâmetro, e por isso vale testar a passagem do carrinho para o pagamento.

## Por que links sem UTM viram Direto ou Não atribuído?

Links sem UTM viram Direto ou Não atribuído porque o GA4 só sabe de onde veio uma visita quando alguém conta para ele. UTM são etiquetas no fim do link, como `utm_source=newsletter`, que dizem a origem, o meio e a campanha. Segundo a [Central de Ajuda sobre construtores de URL](https://support.google.com/analytics/answer/10917952), devem estar sempre presentes `utm_source`, `utm_medium` e `utm_campaign`, e o parâmetro que falta aparece como (not set) nos relatórios.

O segundo problema é o nome. A mesma página avisa que os valores diferenciam maiúsculas de minúsculas, então "Newsletter" e "newsletter" viram duas origens, e recomenda um padrão único, de preferência tudo em minúsculas. As regras de canal, por outro lado, não diferenciam maiúsculas e têm vocabulário fixo. Segundo a página de dimensões de origem de tráfego, o canal E-mail exige "email" na origem ou no meio, e as redes sociais orgânicas exigem um meio como "social" ou uma origem que esteja na lista de sites sociais do Google. Um meio inventado, como "disparo" ou "lista-vip", não se encaixa em nada e cai em Não atribuído.

Num e-commerce brasileiro, os links de mensagens, como listas de transmissão e atendimento, merecem atenção especial, porque sem UTM o GA4 depende só do que o navegador informar sobre a origem. Para dar a esses links um canal próprio, o GA4 permite criar um [grupo de canais personalizado](https://support.google.com/analytics/answer/13051316). Segundo a Central de Ajuda, uma propriedade comum (não 360) aceita dois grupos além do grupo padrão, com até 50 canais cada, e eles podem ser aplicados aos relatórios de forma retroativa. Só que nada disso recupera o link que saiu sem etiqueta, e por isso o padrão de UTM vem antes do relatório.

## Quando a instalação cria sessões sem origem?

A instalação cria sessões sem origem quando a tag do Google não é a primeira coisa a rodar na página ou quando a compra chega ao GA4 por outro caminho. Segundo a [página sobre o valor (not set)](https://support.google.com/analytics/answer/13504892), sessões sem o evento automático `session_start` aparecem com origem (not set) e caem em Não atribuído, e uma das causas citadas é a tag de configuração do Google no Tag Manager (o gerenciador de tags do Google) não usar o acionador de inicialização. A Central de Ajuda sobre boas práticas de marcação acrescenta que eventos disparados antes da configuração são agrupados com o início da sessão, e as visualizações seguintes deixam de se ligar a ela.

A página sobre o (not set) aponta ainda o modo de consentimento: usar o comando `default` de consentimento também para as atualizações, em vez do `update`, pode derrubar o `session_start`.

O último caso é a compra enviada pelo servidor da loja, pelo Measurement Protocol (o caminho para mandar eventos ao GA4 sem passar pelo navegador). Segundo o [guia de envio de eventos do Google](https://developers.google.com/analytics/devguides/collection/protocol/ga4/sending-events?hl=en), o evento só herda a origem, o meio e a campanha da visita quando leva o mesmo `client_id` (identificador do navegador) e o mesmo `session_id` (identificador da visita) dela e chega em até 24 horas do início da sessão. Um `session_id` criado pelo servidor abre uma sessão só do servidor, que pode ficar sem origem, meio e página de entrada. Como o GA4 responde com sucesso mesmo quando a atribuição falha, só o relatório confirma. O estudo sobre [GTM server-side](/gtm-server-side-ecommerce.html) trata da outra forma de rastrear pelo servidor e dos cuidados dela.

| Sinal no relatório | Causa provável |
|---|---|
| Domínio do intermediador de pagamento como origem de vendas | Domínio fora da lista de referências indesejadas |
| Domínio do próprio checkout como origem | Medição entre domínios ausente ou `_gl` perdido no redirecionamento |
| Muitas sessões em Não atribuído com meio preenchido | Meio da UTM fora do vocabulário das regras de canal |
| Campanha ou meio em (not set) | UTM incompleta |
| Origem da sessão em (not set) | Sessão sem `session_start`: tag fora de ordem ou consentimento mal configurado |
| Compras sem origem só nos pedidos enviados pelo servidor | Evento sem o `client_id` e o `session_id` da visita |

*Tabela: leitura da Ganica, com base na documentação do Google Analytics citada no texto.*

![Venda sem origem no GA4: retorno do gateway de pagamento, link sem UTM, tag fora de ordem ou compra enviada sem a sessão](/assets/img/estudos/venda-sem-origem/venda-sem-origem-no-ga4-causas.webp "As quatro causas mais comuns. Imagem: Ganica.")

## Qual é a ordem para investigar a venda sem origem no GA4?

A ordem que a Ganica recomenda começa pelo que não exige programador e parte de uma pergunta de negócio: quanto da receita do mês está em Direto, Não atribuído e (not set) no relatório de atribuição.

1. **Meça o tamanho do problema.** Anote a receita em Direto, Não atribuído e (not set) para comparar depois de cada correção.
2. **Procure domínios de pagamento entre as origens.** Filtre o relatório de aquisição pelo meio "referral" (visita vinda de link de outro site) e procure o intermediador de pagamento e o domínio do checkout.
3. **Ajuste a lista de referências indesejadas.** Inclua os domínios de pagamento e anote a data da mudança, para não comparar antes e depois como iguais.
4. **Teste a passagem para o checkout.** Se o pagamento fica em outro domínio da loja, faça uma compra de teste e confira se o `_gl` chega ao outro lado.
5. **Padronize as UTMs.** Crie uma tabela de origens e meios em minúsculas, com meios que batam com as regras de canal.
6. **Confira a ordem das tags.** No modo de visualização do Tag Manager, a tag de configuração do Google precisa disparar na inicialização, antes de qualquer evento. Na tela de depuração do GA4 (DebugView), o `session_start` precisa aparecer.
7. **Por último, o servidor.** Se a loja envia a compra pelo servidor, confira se o pedido leva o `client_id` e o `session_id` da visita.

Os passos 1 a 5 não pedem programador: bastam acesso de editor no GA4 e quem monta os links. Os passos 6 e 7 pedem quem cuida do Tag Manager ou da plataforma da loja, e o guia de [auditoria de rastreamento no GA4](/auditoria-rastreamento-ga4-gtm-ecommerce.html) mostra como cruzar as compras do GA4 com os pedidos pagos, para saber quantas vendas nem chegam ao relatório. Para funis estranhos, veja o estudo sobre [mais "ver carrinho" que "adicionar ao carrinho"](/ga4-ver-carrinho-maior-que-adicionar-ao-carrinho.html).

## O que ainda não sabemos

Não encontramos dado público que meça quanto da receita dos e-commerces brasileiros fica sem origem no GA4, nem quanto disso é origem perdida e quanto é cliente que voltou. Por isso este estudo não dá um percentual "normal": a referência útil é a da própria loja, antes e depois de cada correção.

A documentação do Google também deixa lacunas. A página de referências indesejadas não diz que a lista corrige dados já coletados, e, no exemplo dela, quem veio pelo domínio antes da exclusão e volta direto segue creditado a ele. E, segundo a Central de Ajuda sobre atribuição, as conversões do modelo baseado em dados podem ser reatribuídas por até 7 dias, o que explica por que números recentes mudam.

Se a venda sem origem é grande o bastante para mudar a decisão de onde investir, vale tratar a medição como parte do diagnóstico. É por onde começa o [diagnóstico de CRO da Ganica](/#diagnostico): saber qual canal vende antes de decidir onde colocar a próxima verba. O estudo sobre [conversão por canal entre novos e recorrentes](/conversao-por-canal-novo-vs-recorrente.html) mostra o passo seguinte, depois que a origem estiver certa. Já o guia para [aumentar as vendas da loja virtual](/como-aumentar-vendas-online.html) ajuda a decidir se o próximo esforço deve ir para as visitas ou para outra parte da venda. Com a origem certa, uma [consultoria de e-commerce](/consultoria-de-ecommerce/) usa o dado para decidir onde mexer na loja.
