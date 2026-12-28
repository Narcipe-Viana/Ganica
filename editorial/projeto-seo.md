# Projeto de SEO: público certo, links internos e fila (aberto em 28/12/2026)

Pedido do Narcipe a partir da leitura do Search Console e do Planejador de palavras-chave.
Números ficam fora deste arquivo porque o repositório é público.

| # | Frente | Situação | O que foi feito |
|---|---|---|---|
| 1 | Página de consultoria | feito, aguarda publicação | Mantém "consultoria de e-commerce" como alvo e soma CRO no título, na descrição, na abertura, na seção própria e numa pergunta nova. A home segue como alvo de "consultoria de CRO para e-commerce". |
| 2 | Interligação por tema | feito, aguarda publicação | Campo `tema` em todos os estudos, `src/_data/temas.json` com o guia de cada tema e bloco no fim do estudo com guia e três vizinhos. Nos 46 estudos, links entre eles dentro do texto e um link para a consultoria com frase própria; o QA exige nos novos. |
| 3 | Páginas com público certo | feito, aguarda publicação | Auditoria de GTM (título, o que a auditoria verifica, passos mais acima), PostHog ao BigQuery (passo a passo), GTM server-side (vale a pena para quem investe em mídia, quem implementa e o que pedir). |
| 4 | Links externos | em espera, por decisão do Narcipe | Candidatos: case de checkout mobile e estudos com dados próprios. |
| 5 | Nome no Pix | feito, aguarda publicação | Resposta ao consumidor no começo e seção separada para o lojista. Não abrir novos artigos nessa linha. |
| 6 | Artigos sugeridos | feito, no ar na fila | Pautas 55 a 58 com `furar_fila` em `editorial/pautas.yml`. |

## Como medir (a partir do fim de janeiro de 2027)
No Search Console, comparar 4 semanas depois da publicação com as 4 anteriores, por página:
posição e cliques das páginas dos itens 3 e 5, impressões de termos de "consultoria" na página de
consultoria e se os estudos novos foram indexados. Pelo volume baixo, ler tendência, não variação
de um dia.
