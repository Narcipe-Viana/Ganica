// Configuração do Eleventy (gerador estático) do site da Ganica.
// O design vive em src/_includes; o conteúdo dos artigos vive em src/artigos/*.md
// e é editado pelo Pages CMS (ver .pages.yml).

import { readFileSync } from "node:fs";

// Largura e altura de uma imagem PNG, JPEG ou WebP do site (para width/height e evitar CLS).
export function dimensoesImagem(src) {
  try {
    const b = readFileSync(new URL(`./src${decodeURI(src)}`, import.meta.url));
    if (b.toString("ascii", 1, 4) === "PNG") return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
    if (b.toString("ascii", 8, 12) === "WEBP") {
      const t = b.toString("ascii", 12, 16);
      if (t === "VP8X") return { w: 1 + b.readUIntLE(24, 3), h: 1 + b.readUIntLE(27, 3) };
      if (t === "VP8 ") return { w: b.readUInt16LE(26) & 0x3fff, h: b.readUInt16LE(28) & 0x3fff };
      if (t === "VP8L") { const v = b.readUInt32LE(21); return { w: (v & 0x3fff) + 1, h: ((v >> 14) & 0x3fff) + 1 }; }
    }
    if (b[0] === 0xff && b[1] === 0xd8) {
      let i = 2;
      while (i < b.length) {
        const m = b[i + 1], len = b.readUInt16BE(i + 2);
        if (m >= 0xc0 && m <= 0xc3) return { w: b.readUInt16BE(i + 7), h: b.readUInt16BE(i + 5) };
        i += 2 + len;
      }
    }
  } catch (e) {}
  return null;
}

const MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
  "agosto", "setembro", "outubro", "novembro", "dezembro"];

function toDate(d) {
  // Datas do YAML sem aspas chegam como Date à meia-noite UTC; com aspas, como texto.
  // Normalizar as duas para meio-dia UTC do mesmo dia, para a ordenação não depender das aspas.
  if (d instanceof Date) return new Date(`${d.toISOString().slice(0, 10)}T12:00:00Z`);
  // datas "AAAA-MM-DD" sem hora: interpretar como meio-dia UTC para não virar o dia anterior no fuso -03
  return new Date(String(d).length === 10 ? `${d}T12:00:00Z` : d);
}

// ids já usados pelo layout dos artigos: um título do corpo não pode repeti-los
const IDS_DO_LAYOUT = ["conteudo", "autor", "contato", "menuToggle", "mobileMenu", "links-fontes", "perguntas-frequentes"];

function ancorar(html) {
  const usados = new Set(IDS_DO_LAYOUT);
  const secoes = [];
  const saida = String(html || "").replace(/<h([23])>([\s\S]*?)<\/h\1>/g, (m, nivel, interno) => {
    const texto = interno.replace(/<[^>]+>/g, "").trim();
    const base = texto.replace(/&[a-z#\d]+;/gi, " ").normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
      .toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "secao";
    let id = base;
    for (let n = 2; usados.has(id); n++) id = `${base}-${n}`;
    usados.add(id);
    // "e-commerce" não quebra no hífen
    const item = { id, texto: texto.replace(/[\p{L}\d]+(?:-[\p{L}\d]+)+/gu, '<span class="nw">$&</span>'), itens: [] };
    if (nivel === "3" && secoes.length) secoes.at(-1).itens.push(item);
    else secoes.push(item);
    return `<h${nivel} id="${id}">${interno}</h${nivel}>`;
  });
  return { html: saida, secoes };
}

export default function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy({ "src/assets": "assets" });
  eleventyConfig.addPassthroughCopy({ "src/favicon.svg": "favicon.svg" });
  eleventyConfig.addPassthroughCopy({ "src/assets/img/favicon-48.png": "favicon-48.png" });
  eleventyConfig.addPassthroughCopy({ "src/assets/img/apple-touch-icon.png": "apple-touch-icon.png" });
  eleventyConfig.addPassthroughCopy({ "CNAME": "CNAME" });
  eleventyConfig.addPassthroughCopy({ "robots.txt": "robots.txt" });
  // Chave do IndexNow (arquivo de 32 caracteres hexadecimais na raiz do site)
  eleventyConfig.addPassthroughCopy({ "src/*.txt": "/" });
  eleventyConfig.addPassthroughCopy({ "src/assets/img/logo-ganica.png": "logo-ganica.png" });

  // Datas
  eleventyConfig.addFilter("dataBR", (d) => {
    const x = toDate(d);
    return `${x.getUTCDate()} de ${MESES[x.getUTCMonth()]} de ${x.getUTCFullYear()}`;
  });
  const MESES_CURTOS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"];
  eleventyConfig.addFilter("dataCurta", (d) => {
    const x = toDate(d);
    return `${String(x.getUTCDate()).padStart(2, "0")} ${MESES_CURTOS[x.getUTCMonth()]} ${x.getUTCFullYear()}`;
  });
  eleventyConfig.addGlobalData("anoAtual", () => new Date().getUTCFullYear());
  eleventyConfig.addFilter("dataISO", (d) => toDate(d).toISOString().slice(0, 10));

  // Tempo de leitura (~200 palavras por minuto, mínimo 2)
  eleventyConfig.addFilter("leitura", (html) => {
    const palavras = String(html || "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
    return Math.max(2, Math.round(palavras / 200));
  });

  // Markdown em linha para campos curtos do front matter (resumo, FAQ, fontes)
  let md;
  eleventyConfig.amendLibrary("md", (lib) => { md = lib; });
  eleventyConfig.addFilter("mdInline", (s) => (md ? md.renderInline(String(s || "")) : s));
  eleventyConfig.addFilter("md", (s) => (md ? md.render(String(s || "")) : s));
  // Markdown -> texto corrido, para o JSON-LD da FAQ (sem tags nem entidades HTML)
  const ENTIDADES = { "&quot;": '"', "&lt;": "<", "&gt;": ">", "&amp;": "&" };
  eleventyConfig.addFilter("mdTexto", (s) => {
    // As listas numeradas viram "1. ...", para a ordem dos passos não se perder
    const html = (md ? md.render(String(s || "")) : String(s || ""))
      .replace(/<ol[^>]*>([\s\S]*?)<\/ol>/g, (m, itens) => { let n = 0; return itens.replace(/<li>/g, () => `${++n}. `); });
    return html.replace(/<[^>]+>/g, "").replace(/&(?:quot|lt|gt|amp);/g, (e) => ENTIDADES[e]).replace(/\s+/g, " ").trim();
  });
  eleventyConfig.addFilter("json", (v) => JSON.stringify(v));
  // Títulos: impede quebra de linha no hífen ("e-" numa linha e "commerce" na outra)
  eleventyConfig.addFilter("semQuebraHifen", (s) =>
    String(s || "")
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/([\p{L}\d]+(?:-[\p{L}\d]+)+)/gu, '<span class="nw">$1</span>'));
  // Contrato modelo: o que está [entre colchetes] vira um campo destacado
  eleventyConfig.addFilter("campos", (s) =>
    String(s || "")
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/\[([^\]]+)\]/g, '<span class="campo">$1</span>'));
  // Etiqueta "Novo": estudo publicado há até 7 dias (o site é regerado todo dia pelo workflow)
  const AGORA = Date.now();
  eleventyConfig.addFilter("ehNovo", (d) => (AGORA - toDate(d).getTime()) <= 7 * 24 * 3600 * 1000);
  eleventyConfig.addFilter("palavras", (html) =>
    String(html || "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length);
  eleventyConfig.addFilter("dataRFC3339", (d) => toDate(d).toISOString());
  eleventyConfig.addFilter("textoPuro", (s) => String(s || "").replace(/<[^>]+>/g, "").replace(/\*\*/g, ""));
  // "CRO · Checkout mobile" -> "Checkout mobile"
  eleventyConfig.addFilter("kickerFim", (s) => String(s || "").split("·").pop().trim());
  eleventyConfig.addFilter("comPonto", (s) => {
    const t = String(s || "").trim();
    return /[.!?]$/.test(t) ? t : `${t}.`;
  });
  // Fonte: "Título | https://..." ou só a URL. Devolve { titulo, url, dominio }.
  const fonte = (s) => {
    const txt = String(s || "").trim();
    const i = txt.lastIndexOf(" | ");
    const url = i >= 0 ? txt.slice(i + 3).trim() : txt;
    let dominio = url;
    try { dominio = new URL(url).hostname.replace(/^www\d?\./, ""); } catch (e) {}
    return { titulo: i >= 0 ? txt.slice(0, i).trim() : dominio, url, dominio };
  };
  eleventyConfig.addFilter("fonte", fonte);
  eleventyConfig.addFilter("fonteUrl", (s) => fonte(s).url);
  eleventyConfig.addFilter("dimensoes", (src) => dimensoesImagem(src));
  eleventyConfig.addFilter("pad2", (n) => String(n).padStart(2, "0"));

  // Índice dos estudos: dá um id a cada h2/h3 do corpo (comAncoras) e devolve a lista
  // de seções com as subseções (indiceDe) para a coluna de leitura do desktop.
  eleventyConfig.addFilter("comAncoras", (html) => ancorar(html).html);
  eleventyConfig.addFilter("indiceDe", (html) => ancorar(html).secoes);
  // Estudo inteiro em Markdown (/slug.md), usado pelo "Copiar markdown"
  eleventyConfig.addFilter("estudoMarkdown", (e, site) => {
    const d = e.data, url = site.url + e.url;
    const partes = [`# ${d.title}`, d.deck, `Por ${site.autor}, Ganica. Publicado em ${toDate(d.date).toISOString().slice(0, 10)}. Original: ${url}`];
    if (d.resposta_curta) partes.push(`**Resposta direta:** ${d.resposta_curta}`);
    if (d.resumo?.length) partes.push("## Resumo rápido", d.resumo.map((r) => `- ${r}`).join("\n"));
    partes.push(String(e.rawInput || "").trim());
    if (d.faq?.length) partes.push("## Perguntas frequentes", ...d.faq.map((f) => `### ${f.pergunta}\n\n${String(f.resposta).trim()}`));
    if (d.fontes) partes.push(`Fontes e metodologia: ${d.fontes}`);
    if (d.fontes_urls?.length) partes.push("## Links das fontes", d.fontes_urls.map(fonte).map((f) => `- [${f.titulo}](${f.url})`).join("\n"));
    // Fora do site, link interno precisa do endereço completo
    return partes.filter(Boolean).join("\n\n").replace(/\]\(\//g, `](${site.url}/`) + "\n";
  });

  // Trilha do tema no fim de cada estudo. No guia do tema entram todos os estudos do tema;
  // nos demais, o guia e os três seguintes em ordem de publicação (em roda), para que
  // todo estudo receba links e não só os mais recentes.
  eleventyConfig.addFilter("trilhaDoTema", (estudos, slug, tema, slugGuia) => {
    const doTema = (estudos || []).filter((e) => e.data.tema === tema && e.url);
    const guia = doTema.find((e) => e.data.slug === slugGuia) || null;
    const ehGuia = slug === slugGuia;
    if (ehGuia) return { guia, ehGuia, itens: doTema.filter((e) => e !== guia) };
    const resto = doTema.filter((e) => e !== guia);
    const i = resto.findIndex((e) => e.data.slug === slug);
    const itens = [];
    for (let n = 1; n <= Math.min(3, resto.length - 1); n++) itens.push(resto[(i + n) % resto.length]);
    return { guia, ehGuia, itens };
  });

  // Topic cluster: devolve o guia principal (pilar) e a alavanca do estudo; no próprio pilar,
  // devolve o mapa completo. Os clusters ficam em _data/clusters.json.
  eleventyConfig.addFilter("clusterDoEstudo", (clusters, slug, estudos) => {
    const achar = (s) => (estudos || []).find((e) => e.data.slug === s && e.url) || null;
    for (const c of Object.values(clusters || {})) {
      const pilar = achar(c.pilar);
      if (!pilar) continue;
      if (slug === c.pilar) {
        const grupos = c.grupos
          .map((g) => ({ ...g, estudos: g.estudos.map((e) => ({ ...e, url: achar(e.slug)?.url })).filter((e) => e.url) }))
          .filter((g) => g.estudos.length);
        return { ...c, ehPilar: true, grupos };
      }
      const grupo = c.grupos.find((g) => g.estudos.some((e) => e.slug === slug));
      if (grupo) {
        // Vizinhos da mesma alavanca, a partir do estudo atual; sem vizinhos, vale a trilha do tema
        const i = grupo.estudos.findIndex((e) => e.slug === slug);
        const vizinhos = [...grupo.estudos.slice(i + 1), ...grupo.estudos.slice(0, i)].map((e) => achar(e.slug)).filter(Boolean);
        return { ...c, ehPilar: false, url: pilar.url, grupo, vizinhos };
      }
    }
    return null;
  });

  // Coleção de estudos publicados, do mais recente para o mais antigo
  eleventyConfig.addCollection("estudos", (api) =>
    api.getFilteredByGlob("src/artigos/*.md")
      .filter((p) => !p.data.rascunho)
      // Mesmo dia: o publicado por último (campo "hora", HH:MM de Brasília) fica no topo
      .sort((a, b) => (toDate(b.data.date) - toDate(a.data.date)) ||
        String(b.data.hora || "00:00").localeCompare(String(a.data.hora || "00:00")))
  );

  // Componentes do design aplicados ao HTML gerado pelo Markdown do corpo:
  // tabela -> .data-table dentro de .data-table-wrap; parágrafo em itálico logo após
  // a tabela -> legenda (.table-caption); citação (>) -> .pull-quote.
  eleventyConfig.addTransform("componentes-prose", function (content) {
    if (!(this.page.outputPath || "").endsWith(".html")) return content;
    let nFigura = 0;
    return content
      .replace(/<table>/g, '<div class="data-table-wrap"><table class="data-table">')
      .replace(/<\/table>\s*<p><em>([\s\S]*?)<\/em><\/p>/g, '</table></div>\n<p class="table-caption">$1</p>')
      .replace(/<\/table>(?!\s*<\/div>)/g, "</table></div>")
      // Imagem do corpo em Markdown, ![alt](/assets/... "legenda"), vira figura com legenda,
      // dimensões reais (sem CLS) e carregamento preguiçoso.
      .replace(/<p>\s*<img src="([^"]+)" alt="([^"]*)"(?: title="([^"]*)")?\s*\/?>\s*<\/p>/g, (m, src, alt, legenda, pos) => {
        const d = dimensoesImagem(src);
        const dim = d ? ` width="${d.w}" height="${d.h}"` : "";
        const cap = legenda ? `<figcaption>${legenda}</figcaption>` : "";
        // Só a imagem que vem antes do primeiro título do corpo carrega com prioridade (LCP);
        // as demais ficam abaixo da primeira tela e não disputam a rede com o texto.
        const naAbertura = !/<h2/.test(content.slice(Math.max(0, content.indexOf('class="prose')), pos));
        const carga = nFigura++ === 0 && naAbertura ? 'loading="eager" fetchpriority="high"' : 'loading="lazy"';
        return `<figure class="figura"><a href="${src}" class="figura-link" aria-label="Abrir imagem em tamanho real"><img src="${src}" alt="${alt}"${dim} ${carga} decoding="async"></a>${cap}</figure>`;
      })
      .replace(/<blockquote>\s*<p>([\s\S]*?)<\/p>\s*<\/blockquote>/g, '<p class="pull-quote">$1</p>');
  });

  return {
    dir: { input: "src", includes: "_includes", data: "_data", output: "_site" },
    markdownTemplateEngine: false,
    htmlTemplateEngine: "njk",
  };
}
