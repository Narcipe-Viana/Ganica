---
title: "Case de CRO: como o checkout mobile quase dobrou a conversão sem um real a mais em mídia"
seo_title: "Case de CRO: conversão do checkout mobile quase dobrou"
og_title: "Case de CRO: o checkout mobile quase dobrou a conversão"
description: "Case de CRO em e-commerce: o checkout mobile convertia cerca de 1 em 5. Depois do diagnóstico e de um checkout novo, perto de 2 em 5. Veja o método."
twitter_description: "Mesmo tráfego, mesma verba. O que mudou foi a etapa final do checkout no celular. O diagnóstico, a correção, a liberação gradual e o resultado."
slug: case-cro-checkout-mobile-conversao
date: '2026-11-07'
hora: "14:05"
updated: '2026-11-07'
usa_dado_cliente: true
breadcrumb: Case de checkout mobile
secao: E-commerce
card_kicker: "Case · Checkout mobile"
tema: checkout
card_destaque: "Conversão do checkout mobile quase dobrou"
card_titulo: "Case de CRO: como o checkout mobile quase dobrou a conversão sem um real a mais em mídia."
card_resumo: "Um e-commerce perdia a maior parte das vendas no último passo do checkout no celular. Mostramos o diagnóstico, a correção, como ela foi liberada aos poucos e o que os números mostraram."
tags_artigo:
  - case de CRO
  - checkout mobile
  - funil de conversão
  - teste com liberação gradual
keywords:
  - case de CRO
  - como melhorar a conversão do checkout
  - conversão checkout mobile
  - abandono no checkout mobile
  - liberação gradual de checkout
sobre:
  - Otimização de conversão (CRO)
  - Checkout de e-commerce
  - Experiência mobile
imagem_og: ''
resposta_curta: "Neste case, o checkout mobile de um e-commerce brasileiro convertia cerca de 1 em cada 5 pessoas que chegavam a ele. O diagnóstico mostrou que a perda estava no último passo: o cliente era tirado da loja para confirmar a identidade e ainda passava por uma segunda verificação. Com um checkout novo, liberado aos poucos, a conversão nessa etapa chegou perto de 2 em cada 5."
deck: "O tráfego era o mesmo e a verba de mídia também. O que mudou foi o último passo do checkout no celular. Este case mostra como a perda foi localizada, o que foi corrigido, como a mudança entrou no ar sem risco e o que os números mostram, com os limites que eles têm."
resumo:
  - "No celular, só **cerca de 1 em cada 5** pessoas que iniciavam o checkout concluíam o pedido. No computador, a proporção era bem maior."
  - "O celular acompanhava o computador até a entrada no checkout. A perda estava concentrada **num passo só**, o final."
  - "Gravações de sessão e mapas de calor mostraram a causa provável: uma **verificação de identidade fora da loja** no momento da compra, seguida de **uma segunda confirmação**."
  - "O checkout novo foi liberado **aos poucos**: primeiro para uma parte pequena do tráfego, depois para metade, ampliando só quando os números se confirmavam."
  - "Depois da mudança, a conversão do checkout mobile chegou **perto de 2 em cada 5**, quase o dobro. A diferença é grande demais para ser explicada por acaso nesse volume."
faq:
  - pergunta: "Como saber se o problema da minha loja está no checkout?"
    resposta: "Abra o funil por etapa e por dispositivo: produto, carrinho, início do checkout e pedido. Se o celular acompanha o computador até o início do checkout e só perde no fim, o problema está no checkout, não no site inteiro. Antes de mexer em qualquer coisa, confira se o evento de compra está sendo registrado corretamente."
  - pergunta: "Vale a pena trocar o checkout inteiro ou só corrigir o que está errado?"
    resposta: "Depende de quantos problemas estão no mesmo lugar e de quanto a plataforma deixa ajustar. Neste case, os problemas estavam encadeados no último passo e não dava para corrigir um sem mexer nos outros, por isso a escolha foi um checkout novo. Quando o problema é isolado, como um botão confuso, a correção pontual costuma ser mais barata e mais rápida."
  - pergunta: "Como lançar um checkout novo sem arriscar as vendas?"
    resposta: "Libere para uma parte pequena do tráfego primeiro, acompanhe pedidos e erros por alguns dias e só então amplie. Se algo der errado, a perda fica limitada a essa parte, e voltar atrás é simples. O ideal é que a divisão entre versões seja registrada na ferramenta de análise, para comparar as duas no mesmo período."
  - pergunta: "Quanto tempo leva para ver o resultado de uma mudança no checkout?"
    resposta: "O checkout é a etapa com mais intenção de compra, então o efeito costuma aparecer em poucas semanas, desde que a loja tenha pedidos suficientes para a comparação. Lojas com pouco volume precisam de um período maior para que a diferença não seja confundida com variação normal."
fontes: "Análise própria da Ganica de um e-commerce brasileiro, com dados anonimizados e apresentados só como proporções arredondadas, ao longo de algumas semanas de 2026. Método: comparação da proporção de pessoas que iniciaram o checkout e concluíram o pedido, separada por dispositivo, no período anterior à mudança e no período posterior. A diferença no celular foi avaliada com um teste de duas proporções, com confiança acima de 99%. A identificação da causa combinou funil por etapa, gravações de sessão e mapas de calor. A projeção de impacto financeiro foi feita antes da mudança, a partir da distância entre a conversão do celular e a do computador. O diagnóstico e as recomendações são da Ganica; a implementação foi feita pelo time de tecnologia do cliente."
fontes_urls:
  - "Motivos de abandono de carrinho e checkout (Baymard Institute) | https://baymard.com/lists/cart-abandonment-rate"
cta_titulo: "Em qual passo a sua loja perde a venda?"
cta_texto: "Este case começou com uma pergunta simples: onde exatamente o celular perde? Um diagnóstico de CRO localiza a etapa, confere a medição, estima quanto ela custa e mostra o que corrigir primeiro na sua operação."
autor_texto: "Sou consultor de CRO focado em e-commerce, com trabalho direto em estrutura de analytics e auditoria comportamental. Este case segue o mesmo processo que uso em todo diagnóstico: localizar a perda, entender a causa, estimar o valor e só então mudar alguma coisa."
rascunho: false
---

## O problema: o celular chegava ao checkout, mas não comprava

O ponto de partida foi uma reclamação comum: "o celular converte mal". A reação natural é redesenhar o site mobile inteiro. Antes disso, a pergunta que importa é outra: **em qual etapa o celular perde?**

Neste e-commerce brasileiro, a resposta veio do funil aberto por etapa e por dispositivo. Funil é a sequência de passos até a compra: ver o produto, colocar no carrinho, iniciar o checkout e concluir o pedido. O celular acompanhava o computador até a entrada no checkout, e em alguns pontos até ia melhor. A distância aparecia só no último passo.

| Etapa | Celular x computador |
|---|---|
| Ver produto e colocar no carrinho | Empate ou celular à frente |
| Do carrinho até iniciar o checkout | Empate ou celular à frente |
| Do início do checkout até o pedido | Computador muito à frente |

*Leitura do funil por dispositivo antes da mudança. Fonte: análise da Ganica, dados anonimizados.*

No celular, só **cerca de 1 em cada 5** pessoas que iniciavam o checkout concluíam o pedido. Esse recorte descartou de saída várias explicações. Se o problema fosse tráfego ruim, preço ou frete, ele apareceria em várias etapas, não só no fim. Uma perda localizada aponta para a mecânica daquele passo. (O método de leitura do funil por dispositivo está detalhado no estudo [Por que o celular converte menos?](/conversao-checkout-mobile-funil-por-dispositivo.html))

## O que foi encontrado: três atritos no último passo

O funil mostra **onde** a venda se perde. Para entender **por quê**, a análise passou para o comportamento: gravações de sessão (vídeos anônimos da navegação) e mapas de calor (onde as pessoas tocam e rolam a tela). Três atritos apareceram, todos no mesmo lugar.

**1. A verificação de identidade tirava o cliente da loja.** Depois de preencher os dados de pagamento e tocar em comprar, o cliente precisava confirmar a identidade com um código recebido fora do site. No celular, isso significa trocar de aplicativo, procurar a mensagem, copiar o código e voltar. Cada troca é uma chance de não voltar, o mesmo risco que aparece na [verificação antifraude durante o pagamento](/antifraude-verificacao-pagamento-abandono.html).

**2. Havia uma segunda confirmação logo depois.** Na volta, o cliente ainda passava por outra checagem de segurança e precisava tocar de novo no botão de compra. As gravações mostravam a dúvida: a verificação já tinha valido? O pedido tinha sido feito ou não?

**3. O botão final não conversava com o texto ao redor.** Em uma das formas de pagamento, a orientação na tela mandava tocar num botão com um nome, mas o botão real tinha outro nome e ficava em outro lugar. Parte das pessoas tocava na área de texto tentando concluir.

> Nenhum dos três problemas era visível na taxa de conversão geral. Todos estavam no passo com mais intenção de compra da loja inteira.

Esses atritos não são raros. Nas [pesquisas da Baymard Institute](/auditoria-ux-baymard-ecommerce.html) com compradores online dos Estados Unidos, checkout longo ou complicado e a exigência de criar conta aparecem entre os motivos declarados para desistir da compra.

O ponto em comum chama atenção: o cliente que chegava até ali já tinha escolhido o produto, aceitado o frete e digitado os dados de pagamento. A loja perdia justamente quem já tinha decidido comprar.

## A decisão: um checkout novo, com o valor estimado antes

Antes de propor a solução, a Ganica estimou **quanto a perda custava**. A conta partiu da distância entre a conversão do celular e a do computador no checkout, em dois cenários: o celular fechando metade dessa distância, ou alcançando o computador. Os dois cenários colocaram a correção do checkout como a ação de maior retorno entre todas as levantadas no diagnóstico.

Essa estimativa mudou a conversa com o cliente. Em vez de "o checkout tem problemas de experiência", a pauta passou a ser "este passo custa este tanto por trimestre". Com o valor na mesa, a prioridade da tecnologia deixou de ser uma disputa de opinião.

A primeira recomendação era corrigir cada atrito: levar a identificação do cliente para antes do checkout, retirar a confirmação duplicada e refazer o botão final. Como os três estavam encadeados e o checkout era personalizado, corrigir um sem mexer nos outros era difícil. A decisão do cliente foi **trocar o checkout inteiro** por uma versão nova, sem a saída da loja no último passo.

O diagnóstico e a recomendação foram da Ganica. A implementação foi do time de tecnologia do cliente.

## Como a mudança entrou no ar sem arriscar as vendas

Trocar o checkout é mexer no ponto mais sensível de uma loja: é ali que o dinheiro entra. Por isso a mudança **não foi ligada para todo mundo de uma vez**.

1. **Primeiro, uma parte pequena do tráfego.** O checkout novo começou com uma fatia pequena dos clientes. O objetivo dessa fase não era medir ganho, era garantir que nada quebrava: pedidos chegando, pagamentos aprovados, nenhum erro novo.
2. **Depois, metade.** Com a primeira fase estável, a versão nova passou a atender metade do tráfego. Com volume maior, os números começaram a ter peso.
3. **Ampliação conforme a confirmação.** A versão nova foi ampliada à medida que os resultados se mantinham.

Essa sequência protege a receita. Se o checkout novo tivesse um defeito, ele atingiria poucos clientes por pouco tempo, e voltar atrás seria imediato.

## O resultado: perto de 2 em cada 5

Comparando o período anterior à mudança com o período posterior, a proporção de pessoas que iniciaram o checkout no celular e concluíram o pedido saiu de **cerca de 1 em cada 5** para **perto de 2 em cada 5**. É quase o dobro.

![Gráfico de linhas semana a semana: a conversão do checkout no celular sai de perto de 100 no índice antes da mudança e passa a oscilar perto de 200 depois que o checkout novo entra no ar; o computador também sobe](/assets/img/estudos/case-checkout-mobile/evolucao-conversao-checkout-mobile.webp "Imagem: Ganica. Índice, celular antes da mudança = 100. Dados anonimizados.")

O gráfico usa um índice para não expor números do cliente: a conversão do celular antes da mudança vale 100, e todo o resto é medido em relação a ela. Um valor de 200 significa o dobro da proporção de antes.

Duas coisas aparecem na evolução. A primeira é a virada: ela começa na semana em que o checkout novo entra no ar e se firma nas semanas seguintes. A segunda é a oscilação. Houve uma semana mais fraca no meio do caminho, e isso é normal quando o número de pedidos por semana é pequeno. Por isso a conclusão se apoia no período inteiro, não numa semana boa.

![Gráfico de barras antes e depois: no índice, o celular vai de 100 para 184 e o computador de 171 para 276](/assets/img/estudos/case-checkout-mobile/antes-depois-checkout-celular-computador.webp "Imagem: Ganica. Índice, celular antes da mudança = 100. Dados anonimizados.")

Três leituras ajudam a entender o tamanho disso:

- **Não é ruído.** Com o volume de pessoas no checkout nos dois períodos, uma diferença desse tamanho tem chance muito pequena de ser variação normal (teste de duas proporções, confiança acima de 99%).
- **Não é medição duplicada.** Antes de comemorar, os registros de compra foram conferidos: nenhum pedido contado duas vezes e nenhum registro sem identificador.
- **Não veio de mais tráfego.** A conta é feita sobre quem já iniciou o checkout, então mais visitas não explicam o ganho. O que subiu foi a proporção dessas pessoas que conclui o pedido.

O computador também melhorou depois da mudança, o que é esperado: ele usa o mesmo checkout. O celular, que perdia mais, foi quem mais ganhou, e a distância entre os dois diminuiu.

No financeiro, o ritmo de pedidos a mais observado nas primeiras semanas ficou **perto do teto** da projeção feita antes da mudança.

## O que ainda não sabemos

Este é um caso, não uma regra. Os limites precisam estar claros:

- **É antes e depois, não um teste lado a lado.** As duas versões rodaram juntas por um tempo, mas a ferramenta de análise não registrava qual versão cada pessoa viu. Por isso a comparação é entre períodos, e qualquer outra coisa que tenha mudado entre eles (campanhas, época do ano, mix de produtos) pode ter pesado no resultado.
- **O período ainda é curto.** São semanas de dado, não meses. O número pode se acomodar para um pouco abaixo do que aparece agora.
- **O checkout novo mudou mais de uma coisa.** Como os três atritos foram resolvidos juntos, não dá para dizer quanto do ganho veio de cada um.
- **Funciona para quem tem o mesmo tipo de perda.** Se a sua loja perde venda no início do funil, e não no checkout, trocar o checkout não resolve.

## O que levar para a sua loja

O resultado não veio de uma ideia criativa. Veio de uma sequência que qualquer operação pode repetir:

1. **Abra o funil por etapa e dispositivo** e encontre o passo onde a distância aparece.
2. **Confira a medição** antes de qualquer conclusão: um evento de compra que falha parece uma queda de conversão.
3. **Assista o comportamento** naquele passo específico, com gravações e mapas de calor, para chegar à causa provável.
4. **Coloque um valor na perda** antes de propor a solução. É isso que faz a correção virar prioridade.
5. **Libere a mudança aos poucos** e registre qual versão cada cliente vê, para comparar as duas no mesmo período.
6. **Meça em pedidos e receita**, não em cliques.

Se você quer saber em qual passo a sua loja perde a venda e quanto isso vale, esse é exatamente o ponto de partida do [diagnóstico de conversão](/#diagnostico). O mesmo método, aplicado de ponta a ponta, é o que descrevemos na página da [consultoria de e-commerce](/consultoria-de-ecommerce/).
