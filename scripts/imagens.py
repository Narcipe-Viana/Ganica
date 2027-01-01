#!/usr/bin/env python3
"""Gera as imagens dos estudos com o Nano Banana (API do Gemini) e insere no Markdown.

Uso:
  python3 scripts/imagens.py --conferir SLUG   # valida a fila, sem chamar a API (sem custo)
  python3 scripts/imagens.py SLUG [SLUG ...]   # gera o que falta e insere no estudo
  python3 scripts/imagens.py --refazer SLUG    # gera de novo as imagens do estudo

Toda imagem segue o mesmo padrão: nasce sobre o fundo da marca (editorial/imagens/fundo.jpg), no
estilo de identidade.txt, e recebe a logo (logo-clara.png) por cima, sem passar pela IA.

Antes de salvar, um modelo de texto lê a imagem pronta. Ela só é aceita se tiver exatamente os
textos que estão entre aspas no prompt; se não tiver, é gerada de novo, até TENTATIVAS vezes, e o
novo pedido diz o que saiu errado. Cada tentativa é cobrada: o consumo de cada uma sai no registro
e no resumo da execução no GitHub.

Cada estudo leva 1 imagem, ou até 2 com "importante: true" na fila. Páginas que não são estudos
(ex.: consultoria-de-ecommerce) também podem ter fila: a imagem é gerada e entra no .njk à mão.

Lê editorial/imagens/fila/SLUG.yml. A chave vem da variável de ambiente GEMINI_API_KEY.
"""
import argparse
import base64
import io
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

RAIZ = Path(os.environ.get("GANICA_RAIZ") or Path(__file__).resolve().parent.parent)
FILA = RAIZ / "editorial" / "imagens" / "fila"
MODELO = os.environ.get("MODELO_IMAGEM") or "gemini-nano-banana-2.1"
MODELO_LEITURA = os.environ.get("MODELO_LEITURA") or "gemini-3.8-flash"
TENTATIVAS = 2              # cada tentativa é cobrada, mesmo quando a imagem é recusada
# US$ por milhão de tokens, sem impostos: (entrada, texto e raciocínio, imagem).
# Tabela de 01/01/2027: https://aistudio.google.com/docs/pricing
PRECOS = {
    "gemini-nano-banana-2.1": (1.50, 7.50, 30.00),
    "gemini-3.8-flash": (1.50, 7.50, 0.0),
}
PARALELO = 4                # imagens geradas ao mesmo tempo
ALT = (60, 140)             # tamanho do texto alternativo, em caracteres
LARGURA_MAX = 1400
PROPORCAO = "4:5"           # a mesma do fundo; boa para ler no celular


def ler_fila(slug):
    """Devolve (caminho do estudo, itens validados). Levanta ValueError com todos os problemas."""
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise ValueError(f"slug inválido: {slug}")
    fila, estudo = FILA / f"{slug}.yml", RAIZ / "src" / "artigos" / f"{slug}.md"
    pagina = RAIZ / "src" / f"{slug}.njk"
    if pagina.exists():
        estudo = None
    for p in (fila, estudo or pagina):
        if not p.exists():
            raise ValueError(f"não existe: {p.relative_to(RAIZ)}")
    dados = yaml.safe_load(fila.read_text(encoding="utf-8")) or {}
    itens, erros = dados.get("imagens") or [], []
    pasta = str(dados.get("pasta") or "")
    if not re.fullmatch(r"[a-z0-9-]+", pasta):
        erros.append("'pasta' deve ter só minúsculas, números e hífens")
    maximo = 2 if dados.get("importante") else 1
    if not 1 <= len(itens) <= maximo:
        erros.append("a fila deve ter 1 imagem (ou até 2 com 'importante: true')")
    corpo = separar(estudo.read_text(encoding="utf-8"))[1] if estudo else ""
    for n, it in enumerate(itens, 1):
        campos = ("arquivo", "alt", "legenda", "prompt") + (("depois_de",) if estudo else ())
        faltam = [c for c in campos if not it.get(c)]
        if faltam:
            erros.append(f"imagem {n}: falta {', '.join(faltam)}")
            continue
        if not re.fullmatch(r"[a-z0-9-]+\.webp", it["arquivo"]):
            erros.append(f"imagem {n}: nome de arquivo inválido ({it['arquivo']})")
        if not ALT[0] <= len(it["alt"]) <= ALT[1]:
            erros.append(f"imagem {n}: o alt tem {len(it['alt'])} caracteres (use de {ALT[0]} a {ALT[1]})")
        if re.search(r'["\[\]\n]', it["alt"] + it["legenda"]):
            erros.append(f"imagem {n}: alt e legenda não podem ter aspas duplas, colchetes ou quebra de linha")
        vezes = corpo.count(it["depois_de"]) if estudo else 1
        if vezes != 1:
            erros.append(f"imagem {n}: o trecho 'depois_de' aparece {vezes} vezes no estudo (precisa ser 1)")
        it["src"] = f"/assets/img/estudos/{pasta}/{it['arquivo']}"
        it["destino"] = RAIZ / "src" / it["src"].lstrip("/")
    if erros:
        raise ValueError("\n  - ".join([f"{slug}:"] + erros))
    return estudo, itens


def separar(texto):
    """Separa o front matter do corpo."""
    m = re.match(r"---\n.*?\n---\n", texto, re.S)
    return (texto[:m.end()], texto[m.end():]) if m else ("", texto)


def inserir(texto, it):
    """Insere a imagem depois do bloco que contém o trecho. Se ela já está lá, atualiza alt e legenda."""
    figura = f'![{it["alt"]}]({it["src"]} "{it["legenda"]}")'
    if it["src"] in texto:
        return re.sub(rf'!\[[^\]]*\]\({re.escape(it["src"])}[^)\n]*?(?:"[^"\n]*")?\)', lambda m: figura, texto)
    cabeca, corpo = separar(texto)
    fim = corpo.find("\n\n", corpo.index(it["depois_de"]))
    fim = len(corpo.rstrip("\n")) if fim < 0 else fim
    return cabeca + corpo[:fim] + "\n\n" + figura + corpo[fim:]


def problemas_no_texto(prompt, lido):
    """Compara o texto lido na imagem com os textos entre aspas do prompt. Lista vazia = confere."""
    def limpo(t):
        return re.sub(r"\s+", " ", t).strip().casefold()
    esperados = [limpo(t) for t in re.findall(r'"([^"]+)"', prompt) if re.search(r"\w", t)]
    resto, problemas = limpo(lido), []
    for t in sorted(esperados, key=len, reverse=True):   # os maiores primeiro: um pode conter o outro
        # Texto inteiro, e não pedaço de outro: "R$ 200" não vale dentro de "R$ 2000" ou "R$ 200,50"
        resto, vezes = re.subn(rf"(?<!\w){re.escape(t)}(?![.,]?\w)", " ", resto, count=1)
        if not vezes:
            problemas.append(f"não encontrado: {t}")
    if re.search(r"\w", resto):
        problemas.append(f"texto a mais: {limpo(resto)}")
    return problemas


def consumo(modelo, resposta):
    """Tokens e custo estimado (US$, sem impostos) de uma chamada. Custo None = preço desconhecido."""
    uso = getattr(resposta, "usage", None)
    total = getattr(uso, "total_tokens", None) or 0
    entrada = getattr(uso, "total_input_tokens", None) or 0
    imagem = sum(m.tokens or 0 for m in getattr(uso, "output_tokens_by_modality", None) or []
                 if m.modality == "image")
    texto = max(total - entrada - imagem, 0)   # inclui o raciocínio do modelo
    precos = PRECOS.get(modelo) if total else None
    custo = sum(t * p for t, p in zip((entrada, texto, imagem), precos)) / 1e6 if precos else None
    return {"entrada": entrada, "texto": texto, "imagem": imagem, "custo": custo}


def somar(partes):
    """Soma consumos. O custo só existe se todas as partes tiverem custo."""
    custos = [p["custo"] for p in partes]
    return {**{k: sum(p[k] for p in partes) for k in ("entrada", "texto", "imagem")},
            "custo": None if None in custos else sum(custos)}


def descrever(c):
    custo = "custo desconhecido" if c["custo"] is None else f"US$ {c['custo']:.4f}"
    return f"{custo} (tokens: {c['entrada']} de entrada, {c['texto']} de texto e raciocínio, {c['imagem']} de imagem)"


def correcao(problemas):
    """Texto somado ao pedido da nova tentativa, com o que saiu errado na anterior."""
    if not problemas:
        return ""
    return ("\n\nA versão anterior desta imagem foi recusada na revisão. Corrija estes pontos e mantenha todo o "
            "resto do pedido:\n" + "\n".join(f"- {p}" for p in problemas) +
            "\nOs únicos textos da imagem são os que estão entre aspas no pedido, escritos letra por letra.")


def ler_texto(cliente, dados):
    r = cliente.interactions.create(
        model=MODELO_LEITURA,
        input=[
            {"type": "text", "text": "Transcreva todo o texto visível nesta imagem, de cima para baixo, "
             "exatamente como está escrito, inclusive erros de grafia, acentos e textos repetidos. "
             "Não corrija nada. Responda só com a transcrição, sem comentários nem formatação."},
            {"type": "image", "mime_type": "image/webp", "data": base64.b64encode(dados).decode()},
        ],
    )
    return r.output_text or "", consumo(MODELO_LEITURA, r)


def aplicar_logo(img):
    """Põe a logo clara na faixa inferior. Devolve False se a faixa não estiver livre."""
    from PIL import Image
    logo = Image.open(RAIZ / "editorial" / "imagens" / "logo-clara.png")
    largura = round(img.width * 0.17)
    logo = logo.resize((largura, round(logo.height * largura / logo.width)), Image.LANCZOS)
    x, y = (img.width - logo.width) // 2, round(img.height * 0.945) - logo.height // 2
    folga = logo.height // 3
    area = img.crop((x - folga, y - folga, x + logo.width + folga, y + logo.height + folga)).convert("L")
    if area.getextrema()[1] > 150:   # algo claro (texto, cartão) invadiu a faixa reservada
        return False
    # A borda de um cartão que entra na faixa aparece como um salto de brilho ao lado da logo
    for x0, x1 in ((round(img.width * 0.2), x - folga), (x + logo.width + folga, round(img.width * 0.8))):
        lado = img.crop((x0, y - folga, x1, y + logo.height + folga)).convert("L")
        linhas = list(lado.resize((1, lado.height), Image.BOX).getdata())
        if max(abs(b - a) for a, b in zip(linhas, linhas[3:])) > 25:
            return False
    img.paste(logo, (x, y), logo)
    return True


def gerar(cliente, it, gastos):
    """Gera, confere e salva uma imagem. Cada tentativa, aceita ou não, entra em 'gastos'."""
    from PIL import Image
    fundo = base64.b64encode((RAIZ / "editorial" / "imagens" / "fundo.jpg").read_bytes()).decode()
    estilo = (RAIZ / "editorial" / "imagens" / "identidade.txt").read_text(encoding="utf-8").strip()
    problemas = []
    for tentativa in range(1, TENTATIVAS + 1):
        r = cliente.interactions.create(
            model=MODELO,
            input=[
                {"type": "text", "text": f"{it['prompt'].strip()}\n\n{estilo}{correcao(problemas)}"},
                {"type": "image", "mime_type": "image/jpeg", "data": fundo},
            ],
            response_format={"type": "image", "mime_type": "image/jpeg",
                             "aspect_ratio": PROPORCAO, "image_size": "2K"},
        )
        gasto = {"arquivo": it["arquivo"], "tentativa": tentativa, "aceita": False, **consumo(MODELO, r)}
        gastos.append(gasto)
        if not getattr(r, "output_image", None) or not r.output_image.data:
            raise RuntimeError(f"a API não devolveu imagem para {it['arquivo']}")
        img = Image.open(io.BytesIO(base64.b64decode(r.output_image.data))).convert("RGB")
        if img.width > LARGURA_MAX:
            img = img.resize((LARGURA_MAX, round(img.height * LARGURA_MAX / img.width)), Image.LANCZOS)
        saida = io.BytesIO()
        img.save(saida, "WEBP", quality=88, method=6)
        lido, leitura = ler_texto(cliente, saida.getvalue())
        gasto.update(somar([gasto, leitura]))
        print(f"consumo de {it['arquivo']}, tentativa {tentativa}: {descrever(gasto)}", flush=True)
        problemas = problemas_no_texto(it["prompt"], lido)
        if not aplicar_logo(img):
            problemas.append("o espaço da logo não ficou livre: a faixa inferior, com 11% da altura, deve "
                             "mostrar só o fundo, com todos os cartões e textos terminando acima dela")
        if not problemas:
            gasto["aceita"] = True
            saida = io.BytesIO()
            img.save(saida, "WEBP", quality=88, method=6)
            it["destino"].parent.mkdir(parents=True, exist_ok=True)
            it["destino"].write_bytes(saida.getvalue())
            return
        print(f"tentativa {tentativa} de {it['arquivo']} recusada: {'; '.join(problemas)}")
    raise RuntimeError(f"{it['arquivo']} não passou na conferência em {TENTATIVAS} tentativas")


def resumir(gastos):
    """Mostra o total gasto e grava a tabela no resumo da execução do GitHub."""
    if not gastos:
        return
    total = f"{len(gastos)} tentativa(s) cobrada(s), {sum(g['aceita'] for g in gastos)} aceita(s): {descrever(somar(gastos))}"
    print(f"consumo total: {total}", flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        linhas = ["### Consumo da API (estimativa, sem impostos)", "", "| Imagem | Tentativa | Resultado | Consumo |",
                  "|---|---|---|---|"]
        linhas += [f"| {g['arquivo']} | {g['tentativa']} | {'aceita' if g['aceita'] else 'recusada'} | {descrever(g)} |"
                   for g in gastos]
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(linhas + ["", f"**Total:** {total}", ""]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--conferir", action="store_true")
    ap.add_argument("--refazer", action="store_true")
    a = ap.parse_args()
    try:
        trabalhos = [ler_fila(s) for s in a.slugs]   # valida tudo antes de gastar
    except ValueError as e:
        sys.exit(f"ERRO: {e}")
    if a.conferir:
        print("Fila válida:", ", ".join(a.slugs))
        return
    fazer = [it for _, itens in trabalhos for it in itens if a.refazer or not it["destino"].exists()]
    falhas, gastos = [], []
    if fazer:
        if not os.environ.get("GEMINI_API_KEY"):
            sys.exit("ERRO: defina GEMINI_API_KEY")
        from google import genai
        local = threading.local()   # um cliente por linha de execução

        def uma(it):
            if not hasattr(local, "cliente"):
                local.cliente = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
            try:
                gerar(local.cliente, it, gastos)
                print(f"gerada: {it['src']} ({it['destino'].stat().st_size // 1024} KB)", flush=True)
            except Exception as e:   # uma imagem com problema não derruba as outras
                falhas.append(it["arquivo"])
                print(f"FALHOU {it['arquivo']}: {str(e)[:300]}", flush=True)

        with ThreadPoolExecutor(PARALELO) as fila:
            list(fila.map(uma, fazer))
        resumir(gastos)
    for estudo, itens in trabalhos:
        for it in itens:
            if not estudo or not it["destino"].exists():
                continue
            texto = estudo.read_text(encoding="utf-8")
            novo = inserir(texto, it)
            if novo != texto:
                estudo.write_text(novo, encoding="utf-8")
                print(f"inserida em {estudo.name}")
    if falhas:
        sys.exit(f"ERRO: sem imagem: {', '.join(falhas)}")


if __name__ == "__main__":
    main()
