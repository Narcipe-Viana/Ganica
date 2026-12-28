---
title: "Auditoria de GTM: como revisar as tags e os scripts de terceiros da sua loja"
seo_title: "Auditoria de GTM: como revisar tags e scripts da sua loja"
og_title: "Auditoria de GTM: o inventário que mostra o que a sua loja carrega"
description: "Auditoria de GTM no e-commerce: como listar cada tag, conferir consentimento, acessos e versões, medir o peso dos scripts e decidir o que remover."
twitter_description: "Tags se acumulam no Tag Manager e quase ninguém sabe o que cada uma faz. O método para auditar scripts de terceiros na loja, medir o custo em velocidade e decidir com dono e finalidade, conferido na documentação oficial em dezembro de 2026."
slug: auditoria-scripts-terceiros-gtm-ecommerce
date: '2026-12-08'
hora: "06:57"
updated: '2026-12-28'
rascunho: false
breadcrumb: Scripts de terceiros no GTM
secao: E-commerce
card_kicker: "Técnico · Tag Manager"
tema: mensuracao
card_destaque: "Cada tag com dono, finalidade e custo"
card_titulo: "Auditoria de GTM: como revisar as tags e os scripts de terceiros da sua loja."
card_resumo: "Como montar o inventário das tags do Google Tag Manager, medir quanto cada script de terceiros pesa na velocidade da loja e decidir o que manter, adiar ou remover, com cada passo conferido na documentação oficial."
tags_artigo:
  - Google Tag Manager
  - scripts de terceiros
  - velocidade do site
  - Core Web Vitals
  - LGPD
keywords:
  - auditoria GTM
  - auditoria Google Tag Manager
  - auditoria GTM scripts de terceiros
  - tags GTM performance
  - tag HTML personalizado GTM
  - scripts de terceiros velocidade e-commerce
  - remover tags Google Tag Manager
sobre:
  - Google Tag Manager
  - Desempenho de sites
  - Core Web Vitals
  - Otimização de conversão (CRO)
imagem_og: ''
resposta_curta: "Uma auditoria de GTM lista cada tag com dono, finalidade e momento de disparo, confere consentimento, acessos e versões do contêiner e mede o peso dos scripts de terceiros bloqueando um de cada vez no Chrome DevTools. Tag sem dono ou sem uso é pausada e depois removida; a que fica deve disparar o mais tarde possível."
deck: "O Google Tag Manager facilita colocar código de terceiros na loja, e é justamente por isso que as tags se acumulam sem que ninguém saiba o que cada uma faz. Este guia mostra o método que a Ganica recomenda para listar, medir e decidir o destino de cada script, com cada comportamento das ferramentas conferido na documentação oficial em dezembro de 2026."
resumo:
  - "Segundo o Web Almanac 2025, do HTTP Archive, **cerca de 9 em cada 10 páginas** da web carregam algum recurso de terceiros, com mediana de **79 solicitações de terceiros** por página no celular."
  - "O Google diz que a melhor forma de evitar problemas de desempenho e de malware no Tag Manager é usar os **modelos de tag prontos**. A tag HTML personalizada roda qualquer código e pede mais cuidado."
  - "Num projeto de e-commerce em que atuamos, investigamos **tags HTML personalizadas de plataformas de dados de terceiros** dentro do GTM. Tags desse tipo costumam coletar sinais de navegação para publicidade, o que também levanta perguntas de LGPD."
  - "O peso de cada script se mede em duas frentes: no laboratório, **bloqueando a solicitação** no Chrome DevTools, e no campo, com os dados de usuários reais dos **últimos 28 dias** no PageSpeed Insights."
  - "A decisão final é simples de registrar: tag sem dono ou sem uso é **pausada e depois removida**; tag que fica dispara o mais tarde possível."
faq:
  - pergunta: "O Google Tag Manager deixa o site lento?"
    resposta: "Depende do que está dentro dele. O guia de boas práticas do web.dev lembra que nenhum acionador dispara antes de o gerenciador de tags carregar e que, quanto mais cedo uma tag dispara, maior o impacto no desempenho. Por isso a auditoria olha tag por tag, e não o GTM como um todo."
  - pergunta: "Bloquear uma tag com exceção de acionador é o mesmo que pausar?"
    resposta: "Não. O guia de boas práticas de tags do web.dev recomenda pausar ou remover a tag que não é usada, em vez de deixá-la ativa e bloqueada por uma exceção de acionador. Segundo o guia, pausar ou remover tira o código da tag do contêiner, o que não acontece quando ela só é bloqueada por uma exceção."
  - pergunta: "Posso impedir que tags HTML personalizadas rodem na loja?"
    resposta: "Sim. O Google documenta listas de permissão e de bloqueio que o código do site envia para a camada de dados antes de qualquer tag disparar, um ajuste feito pelo desenvolvedor e não no painel do GTM. Bloquear a classe `customScripts` impede tags que rodam código livre, inclusive a tag HTML personalizada, e o bloqueio prevalece sobre a permissão."
  - pergunta: "De quanto em quanto tempo devo revisar as tags da loja?"
    resposta: "Depende do ritmo de mudanças da loja. O web.dev, do Google, recomenda auditar e limpar rotineiramente os scripts de terceiros redundantes, sem fixar um prazo. A recomendação da Ganica é revisar o inventário a cada troca de agência, de ferramenta ou de tema da loja, antes de qualquer data de pico de vendas e, fora disso, pelo menos uma vez por trimestre."
fontes: "Central de Ajuda do Google Tag Manager sobre visão geral de consentimento, usuários e permissões, e versões, consultada em 28 de dezembro de 2026. Experiência da Ganica em projeto de e-commerce com tags HTML personalizadas de plataformas de dados de terceiros no Google Tag Manager (sem identificação da empresa, da plataforma da loja ou da plataforma de dados). Documentação oficial consultada em dezembro de 2026: Central de Ajuda do Google Tag Manager (Custom tags; Pause tags; Get started with Tag Manager), guia para desenvolvedores do Tag Manager (Restrict tag deployment), web.dev (Best practices for tags and tag managers, 2021; Efficiently load third-party JavaScript; Third-party JavaScript performance; Identify slow third-party JavaScript; Web Vitals), Chrome for Developers (Request conditions no DevTools; Lighthouse is moving to performance insight audits, abril de 2025; Lighthouse 13.0, outubro de 2025), documentação do PageSpeed Insights (About PageSpeed Insights). HTTP Archive, Web Almanac 2025, capítulo Third Parties (publicado em janeiro de 2026). Estudo Milliseconds Make Millions (Deloitte e 55, encomendado pelo Google, dados do fim de 2019), na página de casos do web.dev. Lei 13.709/2018 (LGPD), arts. 5º, 6º e 7º, no portal do Planalto. O método de inventário e a tabela de decisão são da Ganica. Ferramentas mudam com frequência; confira as páginas oficiais antes de aplicar."
fontes_urls:
  - "Consent mode support e Consent Overview, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/10718549?hl=en"
  - "Managing users and permissions, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/6107011?hl=en-GB"
  - "Publishing, versions, and approvals, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/6107163?hl=en"
  - "Third Parties, Web Almanac 2025 (HTTP Archive) | https://almanac.httparchive.org/en/2025/third-parties"
  - "Custom tags, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/6107167?hl=en"
  - "Pause tags, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/7679308?hl=en"
  - "Get started with Tag Manager, Central de Ajuda do Google Tag Manager | https://support.google.com/tagmanager/answer/2772488?hl=en"
  - "Restrict tag deployment, guia para desenvolvedores do Tag Manager (Google) | https://developers.google.com/tag-manager/web/restrict"
  - "Best practices for tags and tag managers (web.dev, Google) | https://web.dev/articles/tag-best-practices"
  - "Efficiently load third-party JavaScript (web.dev, Google) | https://web.dev/articles/efficiently-load-third-party-javascript"
  - "Desempenho de JavaScript de terceiros (web.dev, Google) | https://web.dev/articles/third-party-javascript?hl=pt-br"
  - "Identificar JavaScript de terceiros lento (web.dev, Google) | https://web.dev/articles/identify-slow-third-party-javascript?hl=pt-br"
  - "Request conditions, documentação do Chrome DevTools (Google) | https://developer.chrome.com/docs/devtools/network-request-blocking"
  - "Lighthouse is moving to performance insight audits (Chrome for Developers) | https://developer.chrome.com/blog/moving-lighthouse-to-insights"
  - "About PageSpeed Insights (Google for Developers) | https://developers.google.com/speed/docs/insights/v5/about"
  - "Web Vitals (web.dev, Google) | https://web.dev/articles/vitals"
  - "Lighthouse 13.0 (Chrome for Developers) | https://developer.chrome.com/blog/lighthouse-13-0"
  - "Milliseconds make millions, estudo de caso (web.dev, Google) | https://web.dev/case-studies/milliseconds-make-millions"
  - "Lei nº 13.709/2018, Lei Geral de Proteção de Dados (Planalto) | https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm"
cta_titulo: "Você sabe o que cada tag da sua loja faz e quanto ela custa?"
cta_texto: "Um diagnóstico de CRO começa pelo que a loja carrega: rastreamento confiável, scripts que se pagam e uma página rápida o bastante para o cliente chegar ao checkout."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics (GTM, GA4, PostHog, BigQuery, Looker Studio) e auditoria comportamental. Toda tag na loja precisa responder a uma pergunta simples: quem usa o dado que ela coleta?"
---

## Por que os scripts de terceiros no GTM pesam na sua loja?

Os scripts de terceiros pesam na loja porque cada um é código de outra empresa que o navegador do cliente precisa baixar e executar, além do próprio site. O Google Tag Manager (GTM), a ferramenta que concentra as tags da loja num só lugar, torna esse acréscimo fácil: basta colar o código numa tag e publicar. Por isso uma auditoria de GTM é, antes de tudo, um inventário do que a loja carrega sem que ninguém tenha decidido de novo se ainda vale a pena.

Esse acúmulo não é exceção. Segundo o [Web Almanac 2025, do HTTP Archive](https://almanac.httparchive.org/en/2025/third-parties), cerca de 9 em cada 10 páginas da web incluem algum recurso de terceiros, e a mediana é de 79 solicitações de terceiros por página no celular e 83 no computador. O mesmo relatório aponta publicidade, análise de dados e redes de distribuição de conteúdo como as categorias mais comuns. São medidas da web inteira, não só de lojas virtuais.

O [guia de boas práticas de tags do web.dev](https://web.dev/articles/tag-best-practices), publicado pelo Google, resume o problema numa observação simples: as tags tendem a se acumular com o tempo. Campanhas acabam, ferramentas mudam e o pixel antigo continua lá, sem dono. É esse acúmulo que a auditoria resolve.

## O que uma auditoria de GTM verifica?

Uma auditoria de GTM verifica o que está no contêiner (o pacote onde ficam todas as tags da loja), quem pode mexer nele e o que ele faz com a página e com os dados do cliente. Na recomendação da Ganica, são cinco frentes:

| Frente | Pergunta que a auditoria responde |
|---|---|
| Tags, acionadores e variáveis | O que dispara, quando, e o que está repetido ou sem uso? |
| Scripts de terceiros | Quanto cada um pesa na velocidade da loja? |
| Consentimento | Cada tag respeita a escolha do visitante sobre cookies? |
| Acessos | Quem pode editar e publicar o contêiner hoje? |
| Versões | O que mudou, quando e por quem? |

*Tabela: roteiro da Ganica.*

![Auditoria de GTM em cinco frentes: tags, scripts de terceiros, consentimento, acessos e versões do contêiner](/assets/img/estudos/auditoria-gtm/auditoria-gtm-o-que-verifica.webp "O que uma auditoria de GTM verifica. Imagem: Ganica.")

O próprio Tag Manager ajuda em três delas. A [visão geral de consentimento](https://support.google.com/tagmanager/answer/10718549?hl=en) mostra num só lugar a configuração de consentimento das tags, depois de ativada nas configurações do contêiner. A [gestão de usuários](https://support.google.com/tagmanager/answer/6107011?hl=en-GB) define quem pode ver, editar e publicar, e vale retirar o acesso de quem saiu da equipe ou de uma agência anterior. E cada publicação fica guardada como uma [versão do contêiner](https://support.google.com/tagmanager/answer/6107163?hl=en), com data e autor, e dá para voltar a uma versão anterior.

A auditoria do contêiner não confere sozinha se os números estão certos. Para evento duplicado, compra que não aparece ou receita diferente da do sistema de pedidos, o caminho é a [auditoria de rastreamento do GA4](/auditoria-rastreamento-ga4-gtm-ecommerce.html).

## Como fazer uma auditoria de GTM em 7 passos?

A auditoria de GTM segue a ordem do barato para o caro: primeiro listar e perguntar, depois medir, por último mexer no contêiner. O método que a Ganica recomenda é este:

1. **Liste todas as tags do contêiner.** Para cada tag, anote o tipo (modelo pronto ou HTML personalizada), o acionador (a regra que diz quando ela dispara) e a data da última alteração.
2. **Dê um dono e uma finalidade para cada tag.** Quem pediu, que decisão o dado apoia e onde esse dado é usado hoje. Tag sem resposta vai para a lista de pausa.
3. **Veja o que dispara em cada página.** Com o modo de visualização do GTM, percorra produto, carrinho e checkout e anote quais tags disparam em cada etapa. O estudo de [auditoria de rastreamento do GA4](/auditoria-rastreamento-ga4-gtm-ecommerce.html) detalha esse uso do modo de visualização.
4. **Meça o peso de cada script no laboratório.** No painel Network do Chrome DevTools, clique com o botão direito na solicitação do script e escolha bloquear. Segundo a [documentação do DevTools](https://developer.chrome.com/docs/devtools/network-request-blocking), a regra aparece na gaveta Request conditions e aceita padrões com asterisco, como `*://exemplo.com`, para bloquear um domínio inteiro. Compare a página com e sem o script.
5. **Repita a medição.** O artigo do web.dev sobre [como identificar JavaScript de terceiros lento](https://web.dev/articles/identify-slow-third-party-javascript?hl=pt-br) recomenda fazer três ou mais medições e olhar a mediana, porque uma rodada só oscila demais.
6. **Confira o efeito em usuários reais.** Depois de cada mudança, acompanhe os dados de campo do PageSpeed Insights, explicados mais abaixo, na parte sobre velocidade.
7. **Pause antes de remover.** Segundo a [Central de Ajuda do Tag Manager](https://support.google.com/tagmanager/answer/7679308?hl=en), a pausa fica no menu de três pontos da tag e só vale depois de salvar e publicar. Acompanhe alguns dias e, se nada que a loja usa parou de funcionar, remova a tag de vez: segundo o guia do web.dev, a tag pausada ainda conta no tamanho do contêiner.

## O que é uma tag HTML personalizada e por que ela pede mais cuidado?

A tag HTML personalizada é o tipo de tag do GTM que aceita qualquer código colado por quem tem acesso ao contêiner (o pacote onde ficam todas as tags da loja). Segundo a [Central de Ajuda do Tag Manager](https://support.google.com/tagmanager/answer/6107167?hl=en), ela existe para instalar tags que ainda não têm modelo pronto na ferramenta, normalmente com o código fornecido pelo próprio fornecedor. A mesma página diz que a melhor forma de evitar problemas de desempenho e de malware é usar os modelos de tag que já vêm no Tag Manager.

A diferença está no que cada tipo pode fazer. O guia do web.dev explica que os modelos personalizados rodam numa versão isolada e mais restrita de JavaScript e, por terem mais limites, têm muito menos chance de causar problema de desempenho ou de segurança. A tag HTML personalizada não tem essa restrição: ela executa qualquer JavaScript na página, inclusive carregando outros scripts. O mesmo guia lembra que ela não é ruim por definição, só é fácil de usar mal.

Por isso cada tag HTML personalizada é a primeira coisa a olhar numa auditoria, e a primeira a ganhar um dono responsável.

## Por que tags de plataformas de dados pedem atenção na auditoria?

Tags de plataformas de dados de terceiros pedem atenção porque juntam código livre, rodando na página, e coleta de sinais de navegação para publicidade. Uma plataforma de dados desse tipo, a DMP (do inglês Data Management Platform, plataforma de gestão de dados), é, em termos simples, uma ferramenta que junta sinais de navegação para montar públicos de publicidade. Num projeto de e-commerce em que atuamos, investigamos tags HTML personalizadas de DMPs dentro do GTM. Para tags desse tipo, a recomendação da Ganica é começar pela pergunta que abre qualquer inventário: o que a tag faz, quem pediu e quem usa o dado que ela coleta.

Esse tipo de tag reúne os dois riscos da auditoria. O primeiro é de velocidade: é código de terceiros, rodando com a liberdade de uma tag HTML personalizada, e o peso dele cresce quanto mais cedo a tag dispara. O segundo é de privacidade. A [Lei Geral de Proteção de Dados](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) define dado pessoal como informação relacionada a pessoa natural identificada ou identificável (art. 5º), exige finalidade informada e tratamento limitado ao mínimo necessário (art. 6º) e lista as hipóteses em que o tratamento é permitido, como o consentimento e o legítimo interesse (art. 7º). Uma tag que coleta identificadores de navegação para publicidade precisa caber nessas regras.

A leitura da Ganica é que a pergunta de LGPD e a pergunta de velocidade têm a mesma resposta: se ninguém na loja sabe dizer a finalidade da tag, ela não deveria estar rodando. Este guia não é orientação jurídica; a base legal de cada ferramenta deve ser validada com quem cuida da privacidade da loja. O estudo sobre [gravação de sessão e LGPD](/gravacao-de-sessao-lgpd-ecommerce.html) aprofunda esse cuidado para ferramentas de comportamento.

## Como saber quanto cada script custa em velocidade?

O custo de um script se mede em duas frentes, porque laboratório e campo respondem perguntas diferentes. Segundo a [documentação do PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about), os dados de laboratório vêm do Lighthouse, que simula o carregamento num único aparelho e numa rede fixa, enquanto os dados de campo vêm do Chrome User Experience Report e mostram a experiência de usuários reais nos últimos 28 dias. Quando uma página não tem dados suficientes, a ferramenta mostra os dados do site inteiro.

A referência de campo são as Core Web Vitals, as métricas de experiência do Google: segundo o [web.dev](https://web.dev/articles/vitals), o bom é o maior conteúdo aparecer em até 2,5 segundos (LCP), a página responder a um toque em até 200 milissegundos (INP) e o layout mudar pouco (CLS de até 0,1), medidos no percentil 75 das visitas, separando celular e computador. Segundo o artigo do web.dev sobre [desempenho de JavaScript de terceiros](https://web.dev/articles/third-party-javascript?hl=pt-br), um script carregado de forma síncrona no caminho de renderização atrasa a leitura do resto da página, e muitas solicitações para servidores diferentes deixam o carregamento mais lento. Quando o peso vem de várias ferramentas de marketing no navegador, vale avaliar se [levar parte das tags para um servidor](/gtm-server-side-ecommerce.html) faz sentido.

No relatório do Lighthouse, a lista de terceiros mudou de lugar. Segundo o [blog do Chrome para desenvolvedores](https://developer.chrome.com/blog/moving-lighthouse-to-insights), de abril de 2025, a antiga auditoria de resumo de terceiros virou o insight de terceiros, troca concluída no [Lighthouse 13, de outubro de 2025](https://developer.chrome.com/blog/lighthouse-13-0).

Por que isso importa para a conversão? O estudo [Milliseconds make millions](https://web.dev/case-studies/milliseconds-make-millions), da Deloitte e da consultoria 55, encomendado pelo Google, acompanhou 37 sites de marcas europeias e americanas no fim de 2019 e associou uma melhora de 0,1 segundo em quatro métricas de velocidade do site no celular a uma taxa de conversão 8,4% maior no varejo, segundo o resumo do estudo publicado na página do web.dev (aumento relativo, e não de 8,4 pontos percentuais). Há ressalvas: segundo o próprio estudo, o efeito só apareceu quando todas as páginas da jornada melhoraram; a página do web.dev avisa que uma das métricas usadas (First Meaningful Paint) foi aposentada; e o estudo cobre só marcas europeias e americanas, sem dados do Brasil. A leitura da Ganica é usar esse número como argumento de que velocidade importa, nunca como previsão do que a sua loja vai ganhar.

## Manter, adiar ou remover: como decidir o destino de cada tag?

A decisão sobre cada tag depende de duas respostas do inventário: se ela tem uso comprovado e quanto ela pesa. O guia do web.dev sobre [carregar JavaScript de terceiros com eficiência](https://web.dev/articles/efficiently-load-third-party-javascript) começa pela regra mais simples: remover o script que não agrega valor claro ao site e, só para o que fica, cuidar do carregamento.

O momento do disparo é a alavanca mais barata. Segundo o guia de boas práticas de tags do web.dev, quanto mais cedo uma tag dispara, maior o impacto no desempenho, e as tags que não são essenciais podem esperar o acionador de janela carregada (Window Loaded). O mesmo guia recomenda pausar ou remover a tag sem uso, em vez de mantê-la ativa e bloqueada por uma exceção de acionador.

| Situação da tag no inventário | Decisão recomendada pela Ganica |
|---|---|
| Sem dono ou sem uso do dado | Pausar, acompanhar alguns dias e remover |
| Ferramenta trocada, tag antiga ainda ativa | Remover depois de confirmar que a nova mede o mesmo |
| Útil, mas dispara logo no início da página | Mudar o acionador para depois do carregamento |
| Útil, tag HTML personalizada com modelo disponível | Trocar pelo modelo pronto do Tag Manager ou da galeria de modelos |
| Útil e pesada no teste de bloqueio | Discutir com o dono se o dado vale o atraso medido |
| Coleta identificadores para publicidade | Conferir finalidade e base legal antes de manter, e se a tag só dispara depois do consentimento quando essa for a base escolhida |

*Tabela: leitura da Ganica, com base na documentação do Google e do web.dev citada no texto.*

![Como decidir o destino de cada tag na auditoria de GTM: pausar a que não tem dono, adiar a que dispara cedo, trocar ou manter](/assets/img/estudos/auditoria-gtm/auditoria-gtm-manter-adiar-remover-tag.webp "Decisão por tag, na leitura da Ganica. Imagem: Ganica.")

Duas proteções evitam que o problema volte. A primeira é olhar o indicador de tamanho do contêiner: segundo a [Central de Ajuda do Tag Manager](https://support.google.com/tagmanager/answer/2772488?hl=en), ele aparece nas páginas de versões quando o contêiner fica grande, e acima de 70% a recomendação do Google é otimizar a configuração. A segunda é restringir o que pode rodar na página. O [guia para desenvolvedores do Tag Manager](https://developers.google.com/tag-manager/web/restrict) documenta listas de permissão e de bloqueio enviadas pela camada de dados antes de qualquer tag disparar; bloquear a classe `customScripts` impede tags que rodam código livre, e o bloqueio sempre prevalece sobre a permissão. Há um cuidado: segundo o mesmo guia, quando existe lista de bloqueio, os modelos personalizados da galeria também deixam de rodar, a menos que a classe `sandboxedScripts` esteja na lista de permissão. O próprio Google recomenda hoje usar modelos personalizados com políticas de modelo no lugar dessas listas.

## O que ainda não sabemos

Não existe, na documentação consultada, um número oficial de quantas tags ou quantos scripts uma loja pode ter. O custo depende do tamanho de cada script, do momento em que ele roda e do aparelho do cliente. Por isso este guia fala em medir cada script na própria loja, e não em um limite.

Também não há estudo público e recente, com dados do Brasil, que ligue a remoção de scripts de terceiros a um ganho de conversão em lojas virtuais. O estudo da Deloitte e da 55 é de 2019, de marcas europeias e americanas, e mede velocidade em geral, não scripts de terceiros. A leitura da Ganica é tratar a auditoria como higiene: ela garante que a loja só carrega o que usa, e o efeito na conversão precisa ser medido em cada caso.

Este guia reúne um caso e a documentação oficial consultada em dezembro de 2026. Se a sua loja nunca passou por esse inventário, ele é um bom começo de um [diagnóstico de CRO](/#diagnostico), e o guia sobre [ferramentas de análise para e-commerce](/ga4-posthog-hotjar-clarity-logrocket-ecommerce.html) ajuda a decidir quais delas a loja de fato precisa manter. Quando o problema de vendas é maior que as tags, veja o que uma [consultoria de e-commerce](/consultoria-de-ecommerce/) analisa além delas.
